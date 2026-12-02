from common import *

from ann import A, HEROES, FOES
def L_of(cid,idx):
    a=A[cid]; ys=np.nonzero((idx>=0).any(1))[0]
    return dict(rigid=a.get('rigid',[]),cx=a['hx'],hip=a['hy'],neck=a['neck'],headX=a['headX'],hw=a['hw'],legs=a['legs'],legY=a['legY'],top=ys.min(),bot=ys.max())
def labels(idx,L,s=None):
    H,W=idx.shape
    Y,X=np.mgrid[0:H,0:W]
    lab=np.ones((H,W),np.int32)
    lab[(Y>L['legY'])&(X>L['legs'][0])&(X<L['legs'][1])]=0
    lab[(Y<L['neck']+1)&(np.abs(X-L['headX'])<L['hw'])]=2
    if s is not None:
        st=steel(s); lb,n=ndi.label(st,np.ones((3,3)))
        if n:
            sz=ndi.sum(st,lb,range(1,n+1))
            for k,z in enumerate(sz,1):
                if z>40: lab[(lb==k)&(lab==0)]=1
    return lab

def rot_inv(px,py,ang):
    c,s=np.cos(ang),np.sin(ang)
    def f(X,Y,_a=None):
        dx,dy=X-px,Y-py
        a=ang if _a is None else _a
        c,s=np.cos(a),np.sin(a)
        return px+c*dx-s*dy, py+s*dx+c*dy
    return f

def bend(idx,L,theta,phi,crouch=0.0,shape=None,dx_up=0.0,s=None):
    """lean upper body back by theta (rad, radius-ramped) about hip; head extra phi about neck.
    crouch: px to lower the upper body (legs compressed). dx_up: shift upper body horizontally."""
    H,W=shape or idx.shape
    lab=labels(idx,L,s)
    px,py=L['cx'],L['hip']
    r0=0.28*(L['hip']-L['top'])
    hx,hy=L['headX'],L['neck']
    def body_inv(X,Y):
        X=X-dx_up; Y=Y-crouch
        dx,dy=X-px,Y-py; r=np.hypot(dx,dy)
        a=theta*np.clip(r/r0,0,1)
        c,s=np.cos(a),np.sin(a)
        return px+c*dx-s*dy, py+s*dx+c*dy
    def head_inv(X,Y):
        U,V=body_inv(X,Y)
        dx,dy=U-hx,V-hy; c,s=np.cos(phi),np.sin(phi)
        return hx+c*dx-s*dy, hy+s*dx+c*dy
    def leg_inv(X,Y):
        if crouch==0: return X,Y
        # compress legs vertically: rows between hip+crouch and bot map to hip..bot
        b=L['bot']+0.5
        V=np.where(Y<b, b-(b-Y)*(b-py)/max(1,(b-py-crouch)), Y)
        return X+dx_up*np.clip((b-Y)/(b-py),0,1)*0, V
    return warp_layers(idx,lab,[(head_inv,2),(body_inv,1),(leg_inv,0)],(H,W))

def weapon_mask(s,min_ratio=5,min_size=30,dil=2):
    st=steel(s); lb,n=ndi.label(st,np.ones((3,3))); out=np.zeros(st.shape,bool)
    for k in range(1,n+1):
        ys,xs=np.nonzero(lb==k)
        if len(ys)<min_size: continue
        c=np.cov(np.vstack([xs,ys]).astype(float)); ev=np.sort(np.linalg.eigvalsh(c))
        if ev[0]<=0.01 or np.sqrt(ev[1]/max(ev[0],1e-3))>=min_ratio: out|=(lb==k)
    return ndi.binary_dilation(out,iterations=dil)

def soft_labels(idx,L,s,sigma=5):
    H,W=idx.shape
    Y,X=np.mgrid[0:H,0:W]
    legs=((Y>L['legY'])&(X>L['legs'][0])&(X<L['legs'][1])).astype(float)
    wm=weapon_mask(s); wm[int(L['bot'])-40:]=False; legs[wm]=0
    head=((Y<L['neck']+1)&(np.abs(X-L['headX'])<L['hw'])).astype(float)
    legs=ndi.gaussian_filter(legs,sigma); head=ndi.gaussian_filter(head,sigma*0.7)
    foot=(Y>L['bot']-34).astype(float); foot=ndi.gaussian_filter(foot,2)
    legs=np.maximum(legs,foot)
    wmk=weapon_mask(s,dil=1); wmk[int(L['bot'])-40:]=False
    legs[wmk]=0
    for (x0,y0,x1,y1) in L.get('rigid',[]):
        o=L.get('ox',0); legs[y0:y1,x0+o:x1+o]=0
    head=np.minimum(head,1-legs)
    return legs,head

def bilin(F,U,V):
    return ndi.map_coordinates(F,[V-0.5,U-0.5],order=1,mode='nearest')

def soft_warp(idx,s,L,T_up,T_head,T_legs,shape=None,iters=4):
    """T_*: inverse maps (X,Y)->(U,V). blended by soft part weights evaluated at the source point."""
    H,W=shape or idx.shape
    legs,head=soft_labels(idx,L,s)
    Y,X=np.mgrid[0:H,0:W].astype(float)+0.5
    Uu,Vu=T_up(X,Y); Uh,Vh=T_head(X,Y); Ul,Vl=T_legs(X,Y)
    U,V=Uu.copy(),Vu.copy()
    for _ in range(iters):
        wl=bilin(legs,U,V); wh=bilin(head,U,V); wu=1-wl-wh
        U=wu*Uu+wh*Uh+wl*Ul; V=wu*Vu+wh*Vh+wl*Vl
    i8=up8(idx)
    return sample8(i8,U,V)

def rot_about(px,py,ang_fn):
    def f(X,Y):
        dx,dy=X-px,Y-py; a=ang_fn(np.hypot(dx,dy)) if callable(ang_fn) else ang_fn
        c,s=np.cos(a),np.sin(a)
        return px+c*dx-s*dy, py+s*dx+c*dy
    return f
def compose(f,g):  # inverse maps: apply f then g  (dest->f->g->src)
    return lambda X,Y: g(*f(X,Y))

def hurt(idx,s,L,theta,phi,shift=0,crouch=0):
    r0=0.25*(L['hip']-L['top'])
    up0=rot_about(L['cx'],L['hip'],lambda r:theta*np.clip(r/r0,0,1))
    up=lambda X,Y:up0(X-shift,Y-crouch)
    hd=compose(up,rot_about(L['headX'],L['neck'],phi))
    b=L['bot']+0.5; py=L['hip']
    lg=(lambda X,Y:(X,Y)) if not crouch else (lambda X,Y:(X,np.where(Y<b,b-(b-Y)*(b-py)/(b-py-crouch),Y)))
    return soft_warp(idx,s,L,up,hd,lg)
