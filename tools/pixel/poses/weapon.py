from poses import *
# centerlines butt->tip as (x,y,halfwidth) in half-res coords; hands (x,y,r) drawn over the weapon; ext boxes (tassels)
WPN = {
 'musashi':   [dict(line=[(118,119,4),(140,107,4),(180,85,3),(212,62,3)], hands=[(128,112,9)], sword=1),
               dict(line=[(66,127,4),(99,140,3),(160,169,3),(212,193,3)], hands=[(62,124,6)], sword=1)],
 'kojiro':    [dict(line=[(106,124,4),(177,120,4.5),(230,111,4.5),(280,103,4.5),(330,93,4),(369,77,3.5)], hands=[(125,122,10),(160,121,10)], sword=1)],
 'tomoe':     [dict(line=[(0,136,4),(200,103,3.5),(245,94,4),(275,87,6),(310,77,7),(340,65,6),(358,54,4)], hands=[(70,129,8),(200,105,9)])],
 'benkei':    [dict(line=[(3,171,4),(75,148,4),(190,100,4),(240,72,4),(262,58,7),(295,38,8),(318,18,7),(333,1,5)], hands=[(75,148,11),(190,100,11)], ext=[(238,66,268,130)])],
 'masamune':  [dict(line=[(125,142,4),(152,137,4),(200,128,3),(250,112,3),(301,88,3)], hands=[(140,137,11)], sword=1)],
 'tadakatsu': [dict(line=[(0,121,4),(250,151,3.5),(265,154,5),(300,158,6),(332,161,4)], hands=[(57,125,8),(165,140,10)], ext=[(222,150,252,200)])],
 'yukimura':  [dict(line=[(0,117,4),(225,135,4),(250,137,5),(290,139,6),(322,140,4)], hands=[(75,125,9),(170,133,10)], ext=[(214,140,236,190),(240,84,262,190)])],
 'yoshitsune':[dict(line=[(148,134,4),(178,121,4),(250,104,4.5),(300,82,4.5),(331,56,3.5)], hands=[(163,125,10)], sword=1)],
 'kenshin':   [dict(line=[(140,133,4),(170,126,4),(256,106,3)], hands=[(150,130,10)], sword=1)],
}

FH={'ronin':[(40,98,8),(108,122,8)],'ronin2':[(25,140,7),(120,135,7)],'guard':[(25,143,9),(167,143,9)],'shingen':[(30,85,9),(180,145,10)],
    'nobunaga':[(60,148,9),(205,140,10)],'oni_red':[(42,170,12),(226,170,11)],'oni_blue':[(40,135,13),(186,147,12)],'kenshin':[]}

def seg_field(shape,line):
    """distance to polyline, arclength t, interpolated half width"""
    H,W=shape; Y,X=np.mgrid[0:H,0:W].astype(float)
    P=np.array([p[:2] for p in line],float); Wd=np.array([p[2] for p in line],float)
    D=np.full(shape,1e9); T=np.zeros(shape); WW=np.zeros(shape); NN=np.zeros(shape)
    cum=np.concatenate([[0],np.cumsum(np.hypot(*np.diff(P,axis=0).T))])
    for i in range(len(P)-1):
        a,b=P[i],P[i+1]; ab=b-a; l2=max(ab@ab,1e-6)
        tt=np.clip(((X-a[0])*ab[0]+(Y-a[1])*ab[1])/l2,0,1)
        dd=np.hypot(X-(a[0]+tt*ab[0]),Y-(a[1]+tt*ab[1]))
        sg=np.sign((X-a[0])*ab[1]-(Y-a[1])*ab[0])
        m=dd<D; D[m]=dd[m]; T[m]=cum[i]+tt[m]*np.sqrt(l2); WW[m]=Wd[i]+(Wd[i+1]-Wd[i])*tt[m]; NN[m]=(sg*dd)[m]
    return D,T,WW,P,cum,NN

def point_at(P,cum,t):
    i=np.clip(np.searchsorted(cum,t)-1,0,len(P)-2); f=(t-cum[i])/np.maximum(cum[i+1]-cum[i],1e-6)
    return P[i]+(P[i+1]-P[i])*f[...,None] if np.ndim(t) else P[i]+(P[i+1]-P[i])*f

def split(cid,idx,s):
    """-> body idx (weapon removed & inpainted), list of weapon layers (idx arrays same size, under-hand parts rebuilt), hand masks"""
    H,W=idx.shape; Y,X=np.mgrid[0:H,0:W]
    pal=to_idx(s)[1]
    body=idx.copy(); layers=[]; handm=np.zeros((H,W),bool)
    removed=np.zeros((H,W),bool)
    st=steel(s)
    for wd in WPN[cid]:
        ln=refine_line(s,wd['line'],wd['hands']); ln=refine_line(s,ln,wd['hands'],R=2)
        D,T,WW,P,cum,NN=seg_field((H,W),ln)
        band=(D<=WW)&(idx>=0)
        # steel components touching the band (cross blades), and ext boxes
        lb,n=ndi.label(st,np.ones((3,3)))
        touch=np.unique(lb[band&st]); touch=touch[touch>0]
        extra=np.isin(lb,touch)&(D<WW+12)
        for (x0,y0,x1,y1) in wd.get('ext',[]):
            x0-=5;y0-=3;x1+=6;y1+=4
            extra|=(X>=x0)&(X<x1)&(Y>=y0)&(Y<y1)&(idx>=0)&~band
        hm=np.zeros((H,W),bool)
        for hx,hy,r in wd['hands']: hm|=(X-hx)**2+(Y-hy)**2<=(r+1)**2
        handm|=hm
        wmask=(band|extra)&(idx>=0)
        wl=np.full((H,W),-1,np.int32); wl[wmask&~hm]=idx[wmask&~hm]
        # rebuild under hands: per-offset stripe profile (mode of nearby clean cross-sections)
        sword=wd.get('sword',0)
        for hx,hy,r in wd['hands']:
            th=T[int(round(hy)),int(round(hx))] if D[int(round(hy)),int(round(hx))]<r+4 else None
            if th is None: continue
            a0,a1=th-r-3,th+r+3
            ref=band&~hm&(((T>=a0-14)&(T<a0))|((T>a1)&(T<=a1+14)&(not sword)))&(idx>=0)
            if sword: ref&=~st
            if ref.sum()<6:
                if not sword: continue
                Lm=lum(pal.astype(float)); zz=band&hm&(idx>=0)&(Lm[np.maximum(idx,0)]<90)
                dk=np.argmin(Lm)
                if zz.sum()<3: continue
                v,c_=np.unique(idx[zz],return_counts=True); mid=v[c_.argmax()]
                nq=np.round(NN).astype(int)
                prof={n:(dk if abs(n)>=int(round(WW.max()))-1 else mid) for n in range(-8,9)}
                zone=(T>=a0)&(T<=a1)&band
                for y,x in zip(*np.nonzero(zone)):
                    n=nq[y,x]; wl[y,x]=prof.get(n,-1) if abs(n)<=WW[y,x] else -1
                continue
            nq=np.round(NN).astype(int)
            prof={}
            for n in np.unique(nq[ref]):
                v=idx[ref&(nq==n)]; vals,cts=np.unique(v,return_counts=True); prof[n]=vals[cts.argmax()]
            zone=(T>=a0)&(T<=a1)&band
            for y,x in zip(*np.nonzero(zone)):
                n=nq[y,x]
                if n in prof: wl[y,x]=prof[n]
                else: wl[y,x]=-1
        # weapon also needs pixels under hand beyond the band? no.
        # remnants: thin bits of the weapon's outline left next to the band
        near=(D<=WW+3)&(idx>=0)&~wmask&~hm
        rest=(idx>=0)&~wmask&~removed
        opened=ndi.binary_opening(rest,structure=np.ones((3,3)))
        thin=near&~opened
        lb2,n2=ndi.label(rest,np.ones((3,3)))
        if n2:
            sz=ndi.sum(rest,lb2,range(1,n2+1)); small_c=np.isin(lb2,1+np.nonzero(sz<150)[0])
            thin|=small_c&(D<=WW+12)
        wl[thin]=idx[thin]; wmask=wmask|thin
        layers.append(dict(NN=NN,idx=wl,line=P,cum=cum,hands=wd['hands'],D=D,WW=WW))
        removed|=wmask&~hm
    body[removed]=-1
    # post-pass: islands left in the body near a weapon belong to the weapon
    for _ in range(4):
        b=body>=0; lb,n=ndi.label(b,np.ones((3,3)))
        if n<2: break
        sz=ndi.sum(b,lb,range(1,n+1)); big_k=np.argmax(sz)+1
        for k in range(1,n+1):
            if k==big_k or sz[k-1]>400: continue
            m=lb==k
            for l in layers:
                if (l['D'][m]<=l['WW'][m]+7).mean()>0.8:
                    l['idx'][m]=idx[m]; body[m]=-1; removed|=m; break
        # thin 1-px lines hanging off the body inside a band zone
        b=body>=0; op=ndi.binary_opening(b,structure=np.ones((2,2)))
        for l in layers:
            z=b&~op&(l['D']<=l['WW']+5)&~handm
            l['idx'][z]=idx[z]; body[z]=-1; removed|=z
    b=body>=0; lb,n=ndi.label(b,np.ones((3,3)))
    if n>1:
        sz=ndi.sum(b,lb,range(1,n+1))
        for k in np.nonzero(sz<30)[0]: body[lb==k+1]=-1
    # inpaint removed pixels only where body lies on both sides of the weapon (the shaft crossed the torso)
    keep=body>=0
    inside=np.zeros((H,W),bool)
    for l in layers:
        gy,gx=np.gradient(l['NN']); g=np.hypot(gx,gy)+1e-6; nx,ny=gx/g,gy/g
        for y,x in zip(*np.nonzero(removed&(l['D']<=l['WW']+6))):
            ok=0
            for sgn in (1,-1):
                hit=False
                for k in range(1,9):
                    xx=int(round(x+sgn*nx[y,x]*k)); yy=int(round(y+sgn*ny[y,x]*k))
                    if 0<=xx<W and 0<=yy<H and keep[yy,xx] and not removed[yy,xx]: hit=True;break
                ok+=hit
            if ok==2: inside[y,x]=True
    if inside.any():
        dist,(iy,ix)=ndi.distance_transform_edt(~keep,return_indices=True)
        body[inside]=body[iy[inside],ix[inside]]
    return body,layers,handm

def refine_line(s,line,hands,R=6,step=0.5):
    rgb=s[...,:3].astype(float); al=(s[...,3]>0).astype(float)
    P=[np.array(p[:2],float) for p in line]; Wd=[p[2] for p in line]
    shifts=[[] for _ in P]
    for i in range(len(P)-1):
        a,b=P[i],P[i+1]; d=b-a; Lg=np.hypot(*d); d/=Lg; nrm=np.array([-d[1],d[0]])
        w=min(Wd[i],Wd[i+1])
        ts=np.arange(0,Lg,1.0); ns=np.arange(-w+0.5,w,1.0)
        best=None
        for sa in np.arange(-R,R+.01,step):
            for sb in np.arange(-R,R+.01,step):
                A=a+nrm*sa; B=b+nrm*sb; dd=B-A; ll=np.hypot(*dd); dd/=ll; nn=np.array([-dd[1],dd[0]])
                tt=ts*ll/Lg
                px=A[0]+tt[:,None]*dd[0]+ns[None,:]*nn[0]; py=A[1]+tt[:,None]*dd[1]+ns[None,:]*nn[1]
                ok=np.ones_like(px,bool)
                for hx,hy,r in hands: ok&=(px-hx)**2+(py-hy)**2>(r+1)**2
                okr=ok.all(1)
                if okr.sum()<4: continue
                cs=[ndi.map_coordinates(rgb[...,c],[py-0.5+0.5,px-0.5+0.5],order=1) for c in range(3)]
                aa=ndi.map_coordinates(al,[py,px],order=1)
                v=sum(np.std(c[okr],axis=0).mean() for c in cs)/3
                # edges must be darker than centre (outline)
                cost=v+200*(1-aa[okr]).mean()
                if best is None or cost<best[0]: best=(cost,sa,sb)
        if best is None: best=(0,0.0,0.0)
        shifts[i].append(nrm*best[1]); shifts[i+1].append(nrm*best[2])
    return [tuple(list(P[k]+(np.mean(shifts[k],axis=0) if shifts[k] else 0))+[Wd[k]]) for k in range(len(P))]
