from weapon import *
import os
OUT=S+'/newart'

def comp(body,layers,hmask):
    """weapon over body, except body (hands) wins inside hand mask"""
    out=body.copy()
    for l in layers:
        w=l['idx']; m=(w>=0)&~(hmask&(body>=0))
        out[m]=w[m]
    return out

def warp_idx(idx,inv,shape):
    H,W=shape; Y,X=np.mgrid[0:H,0:W].astype(float)+0.5
    U,V=inv(X,Y); return sample8(up8(idx),U,V)

def hand_blob(shape,hands,extra=4):
    H,W=shape; Y,X=np.mgrid[0:H,0:W]; m=np.zeros(shape)
    for hx,hy,r in hands: m=np.maximum(m,np.exp(-np.maximum(np.hypot(X-hx,Y-hy)-r,0)**2/(2*(r+extra)**2)))
    return m

def soft_warp2(idx,parts,shape,iters=5):
    """parts: list of (weight field in SOURCE coords (sum<=1), inverse map); remainder weight -> first part"""
    H,W=shape; Y,X=np.mgrid[0:H,0:W].astype(float)+0.5
    maps=[inv(X,Y) for _,inv in parts]
    U,V=maps[0]
    for _ in range(iters):
        ws=[bilin(w,U,V) if w is not None else None for w,_ in parts]
        rest=1-sum(w for w in ws if w is not None)
        U2=np.zeros_like(U); V2=np.zeros_like(V)
        for w,(mu,mv) in zip(ws,maps):
            w=rest if w is None else w
            U2+=w*mu; V2+=w*mv
        U,V=U2,V2
    return U,V

def pick_hurt(m,L,W,H,legs):
    for deg in (13,11,9,7):
        for cr in (0,3,6):
            if clip_count(m,L,np.radians(deg+3),W,H,legs,0,cr)<=4: return deg,cr
    return 6,6

def hurt_frame(cid,idx,s,L,pal):
    H,W=idx.shape
    legs0,_=soft_labels(idx,L,s)
    deg,sh=pick_hurt(idx>=0,L,W,H,legs0)
    o=hurt(idx,s,L,np.radians(deg),np.radians(12),crouch=sh)
    return cleanup(o,pal,idx),(deg,sh)

def legs_together(idx,L,frac=1.0):
    H,W=idx.shape; out=np.full_like(idx,-1)
    out[:int(L['legY'])]=idx[:int(L['legY'])]
    cx=int(round(L['cx'])); bot=L['bot']; y0=L['legY']
    # spread: distance between leg centres near the floor
    row=idx[int(bot)-10]>=0; lb,n=ndi.label(row)
    cs=[np.nonzero(lb==k)[0].mean() for k in range(1,n+1) if (lb==k).sum()>=4]
    D=((max(cs)-min(cs))/2-4)*frac if len(cs)>=2 else 0
    cx=int(round((max(cs)+min(cs))/2)) if len(cs)>=2 else cx
    for y in range(int(y0),H):
        d=int(round(D*np.clip((y-y0)/(bot-y0),0,1)**0.8))
        r=idx[y]; o=np.full(W,-1)
        L_=np.full(W,-1); R_=np.full(W,-1)
        L_[d:]=np.where(np.arange(W-d)<cx, r[:W-d], -1)
        R_[:W-d]=np.where(np.arange(d,W)>=cx, r[d:], -1)
        o=np.where(R_>=0,R_,L_)
        out[y]=o
    return out

def down_frame(cid,idx,s,L,pal,body,layers,hmask):
    H,W=idx.shape
    # fold hands/arms in to the chest before rotating
    hands=[h for l in layers for h in l['hands'] if h[2]<14]+FH.get(cid,[])
    if hands:
        parts=[(None,lambda X,Y:(X,Y))]
        tgx=L['cx']+(L['headX']-L['cx'])*0.6; tgy=L['neck']+(L['hip']-L['neck'])*0.55
        acc=np.zeros((H,W))
        for h in hands:
            hb=hand_blob((H,W),[h],extra=12); hb=np.minimum(hb,1-acc); acc+=hb
            tx=(tgx-h[0])*0.7; ty=(tgy-h[1])*0.7
            parts.append((hb,lambda X,Y,tx=tx,ty=ty:(X-tx,Y-ty)))
        U,V=soft_warp2(body,parts,(H,W))
        b=sample8(up8(body),U,V)
    else:
        b=body.copy()
    b=legs_together(b,L)
    b=cleanup(b,pal,idx)
    r=np.rot90(b,1)        # counter-clockwise: head to the left, chest up
    ys,xs=np.nonzero(r>=0); r=r[ys.min():ys.max()+1,xs.min():xs.max()+1]
    # flatten what hangs below the back (hair, sash) onto the floor
    hh,ww_=r.shape; m=r>=0
    cols=[np.nonzero(m[:,x])[0] for x in range(ww_)]
    # back line: per column, bottom of the largest vertical run (the body, not thin strands)
    bots=[]
    for x in range(ww_):
        c=m[:,x]
        if c.sum()<6: continue
        lb,n=ndi.label(c); sz=ndi.sum(c,lb,range(1,n+1)); k=np.argmax(sz)+1
        if sz[k-1]>=0.5*c.sum(): bots.append(np.nonzero(lb==k)[0].max())
    G=int(np.percentile(bots,60)) if bots else hh-1
    if G<hh-1:
        k=0.25
        Hn=G+1+int(np.ceil((hh-1-G)*k))+1
        Y,X=np.mgrid[0:Hn,0:ww_].astype(float)+0.5
        V=np.where(Y<G+1,Y,G+1+(Y-G-1)/k)
        r=sample8(up8(r),X,V)
        ys,xs=np.nonzero(r>=0); r=r[:ys.max()+1]
    h,w=r.shape
    wls=[]
    for l in layers:
        P=l['line']; ang=np.arctan2(P[-1][1]-P[0][1],P[-1][0]-P[0][0])
        cxw,cyw=np.mean(P,axis=0)
        Hs=int(max(H,W)*1.5); Wp=Hs
        def inv(X,Y,ang=ang,cxw=cxw,cyw=cyw):
            dx,dy=X-Wp/2,Y-Hs/2; c,s_=np.cos(ang),np.sin(ang)
            return cxw+c*dx-s_*dy, cyw+s_*dx+c*dy
        wl=warp_idx(l['idx'],inv,(Hs,Wp)); wl=cleanup(wl,pal,idx)
        ys2,xs2=np.nonzero(wl>=0); wls.append(wl[ys2.min():ys2.max()+1,xs2.min():xs2.max()+1])
    ww=max([x.shape[1] for x in wls],default=0)
    CW=max(W,w+12,ww+12); CW+=CW%2
    can=np.full((H,CW),-1,np.int32)
    gy=int(L['bot'])+1
    ox=(CW-w)//2
    for k,wl in enumerate(wls):
        wh,wwk=wl.shape; wx=(CW-wwk)//2+6+8*k; wy=gy-wh-3-4*k
        m=wl>=0; can[wy:wy+wh,wx:wx+wwk][m]=wl[m]
    if h>gy: return None
    m=r>=0; can[gy-h:gy,ox:ox+w][m]=r[m]
    return can

def clip_count(m,L,th,W,H,legs,shift=0,crouch=0):
    ys,xs=np.nonzero(m); w=1-legs[ys,xs]; r0=0.25*(L['hip']-L['top'])
    dx,dy=xs-L['cx'],ys-L['hip']; r=np.hypot(dx,dy); a=th*np.clip(r/r0,0,1)*w
    x2=L['cx']+np.cos(a)*dx+np.sin(a)*dy+shift*w; y2=L['hip']-np.sin(a)*dx+np.cos(a)*dy+crouch*w
    return ((x2<0)|(y2<0)|(x2>=W)).sum()

def hurt_wpn(cid,idx,s,L,pal,body,layers,hmask,deg=None,dip=14):
    H,W=idx.shape
    legs0,_=soft_labels(idx,L,s)
    deg,sh=pick_hurt(body>=0,L,W,H,legs0)
    th=np.radians(deg); r0=0.25*(L['hip']-L['top'])
    up0=rot_about(L['cx'],L['hip'],lambda r:th*np.clip(r/r0,0,1)); up=lambda X,Y:up0(X,Y-sh)
    hd=compose(up,rot_about(L['headX'],L['neck'],np.radians(12)))
    bb_=L['bot']+0.5; pyy=L['hip']
    lg=lambda X,Y:(X,np.where(Y<bb_,bb_-(bb_-Y)*(bb_-pyy)/(bb_-pyy-sh),Y))
    legs,head=soft_labels(idx,L,s)
    U,V=soft_warp2(body,[(None,up),(head,hd),(legs,lg)],(H,W))
    bw=sample8(up8(body),U,V)
    # weapon: carried by the hands (body rotation) then its tip dips around the grip
    l=layers[0]; gh=[h for h in l['hands'] if h[2]<14]; px=np.mean([h[0] for h in gh]); py=np.mean([h[1] for h in gh])
    # where the grip went under the body rotation (forward map)
    dx,dy=px-L['cx'],py-L['hip']; rr=np.hypot(dx,dy); a=th*min(1,rr/r0); c,s_=np.cos(a),np.sin(a)
    gx,gy=L['cx']+c*dx+s_*dy, L['hip']-s_*dx+c*dy+sh
    tot=a-np.radians(dip)
    def wi(X,Y):
        # inverse: rotate about the new grip by -tot, then translate back to the old grip
        ddx,ddy=X-gx,Y-gy; cc,ss=np.cos(tot),np.sin(tot)
        return px+cc*ddx-ss*ddy, py+ss*ddx+cc*ddy
    Y_,X_=np.mgrid[0:H,0:W].astype(float)+0.5
    hm2=sample8(up8(hmask.astype(np.int32)),*up(X_,Y_))>0
    out=bw.copy()
    for ll in layers:
        wv=warp_idx(ll['idx'],wi if ll is l else up,(H,W))
        m=(wv>=0)&~(hm2&(bw>=0)); out[m]=wv[m]
    return cleanup(out,pal,idx),(deg,sh)

def wind_frame(cid,idx,s,L,pal,body,layers,hmask):
    H,W=idx.shape
    crouch=4; lean=np.radians(5)
    r0=0.25*(L['hip']-L['top'])
    up=lambda X,Y: rot_about(L['cx'],L['hip'],lambda r:lean*np.clip(r/r0,0,1))(X,Y-crouch)
    hd=compose(up,rot_about(L['headX'],L['neck'],np.radians(-4)))
    b=L['bot']+0.5; py=L['hip']
    lg=lambda X,Y:(X,np.where(Y<b,b-(b-Y)*(b-py)/(b-py-crouch),Y))
    legs,head=soft_labels(idx,L,s)
    if not layers:
        parts=[(None,up),(head,hd),(legs,lg)]
        fh=FH.get(cid,[])
        if fh:
            P_=PADX
            h=max(fh,key=lambda h:h[0]); hb=hand_blob((H,W),[(h[0]+P_,h[1],h[2])],extra=8); hb=np.minimum(hb,1-legs-head)
            parts.append((hb,lambda X,Y:up(X+8,Y+6)))
        U,V=soft_warp2(idx,parts,(H,W))
        return cleanup(sample8(up8(idx),U,V),pal,idx),None
    hands=[h for l in layers for h in l['hands']]
    l=layers[0]
    gh=[h for h in l['hands'] if h[2]<14]
    px=np.mean([h[0] for h in gh]); py_=np.mean([h[1] for h in gh])
    best=None
    P=max(1.0,max(np.hypot(h[0]-px,h[1]-py_) for h in gh))
    two=len(gh)>1
    amax=max(18,min(40,np.degrees(14/P))) if two else 40
    cands=[a_ for a_ in (40,34,28,22,18,15,12,8) if a_<=amax+0.1] or [8]
    if cid=='benkei': cands=[-12]
    for adeg in cands:
        a=np.radians(adeg); bx,by=(-12,-2) if two else (-10,-6)
        # inverse: undo translation, then rotate back about pivot
        wi=lambda X,Y,a=a: rot_about(px,py_,a)(X-bx,Y-by-crouch*0.5)
        ok=True; outw=[]
        for ll in layers:
            if ll is layers[0] or cid!='musashi':
                wv=warp_idx(ll['idx'],wi,(H,W))
            else:  # musashi's second blade follows the body lean only
                wv=warp_idx(ll['idx'],up,(H,W))
            outw.append(wv)
        tot=sum((ll['idx']>=0).sum() for ll in layers); got=sum((w>=0).sum() for w in outw)
        # pixels pushed off the canvas: forward-map the weapon pixels
        ys,xs=np.nonzero(layers[0]['idx']>=0); dx,dy=xs-px,ys-py_
        x2=px+np.cos(a)*dx+np.sin(a)*dy+bx; y2=py_-np.sin(a)*dx+np.cos(a)*dy+by-crouch*0.5
        if ((x2<0)|(y2<0)|(x2>=W)|(y2>=H)).sum()<=3: best=(adeg,wi,outw); break
    if best is None: best=(adeg,wi,outw)
    adeg,wi,outw=best
    hb=hand_blob((H,W),gh,extra=6)
    hb=np.minimum(hb,1-legs)
    hd2=np.minimum(head,1-hb)
    U,V=soft_warp2(body,[(None,up),(hd2,hd),(legs,lg),(hb,wi)],(H,W))
    bw=sample8(up8(body),U,V)
    hm2=sample8(up8(hmask.astype(np.int32)),*wi(*(np.mgrid[0:H,0:W][::-1].astype(float)+0.5)))>0
    out=bw.copy()
    for wv in outw:
        m=(wv>=0)&~(hm2&(bw>=0)); out[m]=wv[m]
    return cleanup(out,pal,idx),dict(angle=adeg,pivot=(float(px),float(py_)),shift=(bx,by-crouch*0.5))

def wpn_layer(cid,layers,pal,idx):
    l=layers[0]; w=l['idx']; ys,xs=np.nonzero(w>=0)
    y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
    crop=w[y0:y1,x0:x1]
    hands=[h for h in l['hands'] if h[2]<14]; P=l['line']
    grip=(np.mean([h[0] for h in hands]),np.mean([h[1] for h in hands]))
    rgba=big(to_rgba(crop,pal))
    Image.fromarray(rgba).save(f'{OUT}/{cid}_wpn.png')
    return dict(file=f'art/{cid}_wpn.png', size=[int(rgba.shape[1]),int(rgba.shape[0])],
        pivot=[round(2*(grip[0]-x0),1),round(2*(grip[1]-y0),1)],
        pivot_in_idle=[round(2*grip[0],1),round(2*grip[1],1)], offset_in_idle=[int(2*x0),int(2*y0)],
        tip_in_idle=[round(2*float(P[-1][0]),1),round(2*float(P[-1][1]),1)],
        butt_in_idle=[round(2*float(P[0][0]),1),round(2*float(P[0][1]),1)],
        angle_deg=round(float(np.degrees(np.arctan2(P[-1][1]-P[0][1],P[-1][0]-P[0][0]))),1),
        hands_in_idle=[[2*h[0],2*h[1],2*h[2]] for h in hands])

def sheet(cid,frames):
    tiles=[]
    for name,rgba in frames:
        if rgba is None: continue
        bg=np.full(rgba.shape,128,np.uint8); bg[...,3]=255; m=rgba[...,3]>0; bg[m]=rgba[m]
        im=Image.fromarray(bg)
        tiles.append(im)
    Hh=max(t.height for t in tiles); Wt=sum(t.width+16 for t in tiles)
    sh=Image.new('RGB',(Wt,Hh),(128,128,128)); x=0
    for t in tiles: sh.paste(t,(x,Hh-t.height)); x+=t.width+16
    from PIL import ImageDraw
    d=ImageDraw.Draw(sh)
    for xx in range(0,sh.width,8): d.point((xx,Hh-1),fill=(90,90,90))
    sh=sh.resize((sh.width*2//2*1,sh.height),Image.NEAREST)  # files are already 2x of the pixel grid
    sh.save(f'{OUT}/sheet_{cid}.png')

def despeck(v,minsz=40):
    m=v>=0; lb,n=ndi.label(m,np.ones((3,3)))
    if n>1:
        sz=ndi.sum(m,lb,range(1,n+1))
        for k in np.nonzero(sz<minsz)[0]: v[lb==k+1]=-1
    return v

PADX=40
def pad_all(idx,s,L,body,layers,hmask,P=PADX):
    pw=((0,0),(P,P))
    idx2=np.pad(idx,pw,constant_values=-1); s2=np.pad(s,((0,0),(P,P),(0,0)))
    L2=dict(L); L2.update(ox=P,cx=L['cx']+P,headX=L['headX']+P,legs=(L['legs'][0]+P,L['legs'][1]+P))
    body2=np.pad(body,pw,constant_values=-1); hm2=np.pad(hmask,pw)
    lay2=[]
    for l in layers:
        d=dict(l); d['idx']=np.pad(l['idx'],pw,constant_values=-1)
        d['line']=l['line']+np.array([P,0]); d['hands']=[(h[0]+P,h[1],h[2]) for h in l['hands']]
        d['D']=np.pad(l['D'],pw,constant_values=1e9); d['WW']=np.pad(l['WW'],pw,mode='edge'); d['NN']=np.pad(l['NN'],pw,mode='edge')
        lay2.append(d)
    return idx2,s2,L2,body2,lay2,hm2

def keep_largest(v):
    m=v>=0; lb,n=ndi.label(m,np.ones((3,3)))
    if n>1:
        sz=ndi.sum(m,lb,range(1,n+1)); v[(lb!=np.argmax(sz)+1)&m]=-1
    return v

def run(cid):
    os.makedirs(OUT,exist_ok=True)
    s0=small(load(cid,'idle')); idx0,pal=to_idx(s0); L0=L_of(cid,idx0); H,W0=idx0.shape
    res={}; info={}
    if cid in WPN: body,layers,hmask=split(cid,idx0,s0)
    else: body,layers,hmask=idx0.copy(),[],np.zeros(idx0.shape,bool)
    idx,s,L,body,layers,hmask=pad_all(idx0,s0,L0,body,layers,hmask)
    if layers: h,deg=hurt_wpn(cid,idx,s,L,pal,body,layers,hmask)
    else: h,deg=hurt_frame(cid,idx,s,L,pal)
    res['hurt']=h; info['hurt']=deg
    wd,winfo=wind_frame(cid,idx,s,L,pal,body,layers,hmask); res['wind']=wd; info['wind']=winfo
    dn=down_frame(cid,idx0,s0,L0,pal,*(split(cid,idx0,s0) if cid in WPN else (idx0.copy(),[],np.zeros(idx0.shape,bool))))
    saved={}; files={}
    Hb,Wb=load(cid,'idle').shape[:2]
    for k,v in list(res.items())+[('down',dn)]:
        if v is None: continue
        v=despeck(v)
        if k!='down': v=keep_largest(v)
        if k!='down':
            # symmetric crop around the original canvas so bottom-centre anchoring keeps the feet in place
            xs=np.nonzero((v>=0).any(0))[0]; P=PADX
            m=max(0,P-xs.min(),xs.max()+1-(P+W0)); m+=m%1
            v=v[:,P-m:P+W0+m]
            rgba=big(to_rgba(v,pal))
            if m==0: rgba=rgba[:,:Wb]
            info.setdefault('extra_px_each_side',{})[k]=int(2*m)
        else:
            rgba=big(to_rgba(v,pal))
        rgba=rgba[:Hb]
        if rgba.shape[0]<Hb: rgba=np.vstack([np.zeros((Hb-rgba.shape[0],)+rgba.shape[1:],np.uint8),rgba])
        p=f'{OUT}/{cid}_{k}.webp'
        Image.fromarray(rgba).save(p,'WEBP',lossless=True,quality=100); saved[k]=rgba; files[k]=p
    if layers: info['wpn']=wpn_layer(cid,[dict(l,line=l['line']-np.array([PADX,0]),hands=[(h[0]-PADX,h[1],h[2]) for h in l['hands']],idx=l['idx'][:,PADX:-PADX]) for l in layers],pal,idx0); files['wpn']=f'{OUT}/{cid}_wpn.png'
    fr=[('idle',load(cid,'idle')),('wind',saved.get('wind')),('atk',load(cid,'atk')),('hurt',saved.get('hurt')),('down',saved.get('down')),('blk',load(cid,'blk'))]
    sheet(cid,fr)
    info['files']=files
    return info

if __name__=='__main__':
    for cid in sys.argv[1].split(','):
        print(cid,run(cid))
