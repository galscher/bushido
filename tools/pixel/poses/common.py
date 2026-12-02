import numpy as np
from PIL import Image
from scipy import ndimage as ndi
ART='/home/claude/bushido/art'
S='/tmp/claude-0/-home-claude-bushido/ad9b1cb1-66a6-5133-a4f1-c322260c0127/scratchpad/r2'
def load(cid,pose):
    a=np.array(Image.open(f'{ART}/{cid}_{pose}.webp').convert('RGBA'))
    return a
def small(a): return a[::2,::2].copy()
def big(s): return s.repeat(2,0).repeat(2,1)
def hsv(s):
    rgb=s[...,:3].astype(float)/255
    mx=rgb.max(-1); mn=rgb.min(-1)
    sat=np.where(mx>0,(mx-mn)/np.maximum(mx,1e-6),0)
    return mx,sat
def steel(s):
    v,sat=hsv(s); r,g,b=[s[...,i].astype(int) for i in range(3)]
    return (s[...,3]>0)&(sat<0.28)&(v>0.55)&(b>=r-12)
import sys, json
sys.path.insert(0,'/home/claude/bushido/tools/pixel')
from rig import rig_one

def to_idx(s):
    """RGBA small array -> (idx HxW int32 with -1 transparent, palette Nx4)"""
    al=s[...,3]>0
    flat=s.reshape(-1,4).copy(); flat[~al.ravel()]=0
    pal,inv=np.unique(flat[al.ravel()],axis=0,return_inverse=True)
    idx=np.full(al.shape,-1,np.int32); idx[al]=inv.ravel()
    return idx,pal
def to_rgba(idx,pal):
    out=np.zeros(idx.shape+(4,),np.uint8); m=idx>=0; out[m]=pal[idx[m]]; return out

def scale2x(a):
    p=np.pad(a,1,mode='edge')
    A=p[:-2,1:-1];B=p[1:-1,2:];C=p[1:-1,:-2];D=p[2:,1:-1];P=a
    e0=np.where((C==A)&(C!=D)&(A!=B),A,P)
    e1=np.where((A==B)&(A!=C)&(B!=D),B,P)
    e2=np.where((D==C)&(D!=B)&(C!=A),C,P)
    e3=np.where((B==D)&(B!=A)&(D!=C),D,P)
    H,W=a.shape; o=np.empty((2*H,2*W),a.dtype)
    o[0::2,0::2]=e0;o[0::2,1::2]=e1;o[1::2,0::2]=e2;o[1::2,1::2]=e3
    return o
def up8(a):
    # pad by 1 with -1 so edges get smoothed against transparency
    return scale2x(scale2x(scale2x(a)))

def sample8(i8,u,v):
    H8,W8=i8.shape
    x=np.floor(u*8).astype(int); y=np.floor(v*8).astype(int)
    ok=(x>=0)&(y>=0)&(x<W8)&(y<H8)
    out=np.full(u.shape,-1,i8.dtype)
    out[ok]=i8[y[ok],x[ok]]
    return out

def warp_layers(idx,label,layers,shape):
    """layers: list of (fn(X,Y)->(U,V), label_id) priority order; X,Y dest pixel centres."""
    H,W=shape
    Y,X=np.mgrid[0:H,0:W].astype(float)+0.5
    i8=up8(idx); l8=label.repeat(8,0).repeat(8,1)
    out=np.full((H,W),-1,np.int32)
    for fn,lid in layers:
        U,V=fn(X,Y)
        si=sample8(i8,U,V); sl=sample8(l8,U,V)
        take=(out<0)&(si>=0)&((sl==lid) if lid is not None else True)
        out[take]=si[take]
    return out

def landmarks(cid,pose='idle'):
    r=rig_one(f'{ART}/{cid}_{pose}.webp')
    s=small(load(cid,pose)); H,W=s.shape[:2]
    al=s[...,3]>0
    ys,xs=np.nonzero(al); top,bot=ys.min(),ys.max()
    hip=r['hipY']*H; cx=r['crotchX']*W
    if not (.55<=r['hipY']<=.82): hip=top+(bot-top)*.62
    row=np.nonzero(al[int(hip)])[0]
    if not (row.min()<cx<row.max()): cx=(np.median(row))
    return dict(H=H,W=W,top=top,bot=bot,hip=hip,cx=cx,neck=r['neckY']*H,headX=r['headX']*W,feet=[f*W for f in r['feet']])

def outline_cols(idx,pal):
    m=idx>=0
    er=ndi.binary_erosion(m,structure=np.ones((3,3)),border_value=0)
    b=m&~er
    return np.unique(idx[b])

def lum(c): return 0.3*c[...,0]+0.59*c[...,1]+0.11*c[...,2]

def cleanup(idx,pal,src_idx):
    """fill pinholes, drop orphans, restore a dark 1px rim where light pixels touch transparency"""
    m=idx>=0
    st4=np.array([[0,1,0],[1,1,1],[0,1,0]])
    for _ in range(2):
        n=ndi.convolve(m.astype(int),st4,mode='constant')-m
        # pinholes: transparent with >=3 opaque 4-neighbours -> fill with most common neighbour
        hole=(~m)&(n>=3)
        if hole.any():
            p=np.pad(idx,1,constant_values=-1)
            nb=np.stack([p[:-2,1:-1],p[2:,1:-1],p[1:-1,:-2],p[1:-1,2:]],-1)
            for y,x in zip(*np.nonzero(hole)):
                v=nb[y,x]; v=v[v>=0]; vals,cts=np.unique(v,return_counts=True); idx[y,x]=vals[cts.argmax()]
        orphan=m&(n<=0)
        idx[orphan]=-1
        m=idx>=0
    # also fill enclosed transparent regions (holes) small
    filled=ndi.binary_fill_holes(m)
    lab,nl=ndi.label(filled&~m)
    if nl:
        sizes=ndi.sum(np.ones_like(lab),lab,range(1,nl+1))
        for k,sz in enumerate(sizes,1):
            if sz<=12:
                ys,xs=np.nonzero(lab==k)
                for y,x in zip(ys,xs):
                    d=idx[max(0,y-2):y+3,max(0,x-2):x+3]; d=d[d>=0]
                    if len(d): v,c=np.unique(d,return_counts=True); idx[y,x]=v[c.argmax()]
    m=idx>=0
    # rim: opaque pixels with a transparent 4-neighbour
    tr=np.pad(~m,1,constant_values=True)
    rim=m&(tr[:-2,1:-1]|tr[2:,1:-1]|tr[1:-1,:-2]|tr[1:-1,2:])
    oc=outline_cols(src_idx,pal); oc=oc[lum(pal[oc].astype(float))<70]
    if len(oc)==0: return idx
    L=lum(pal.astype(float))
    bad=rim&(L[np.maximum(idx,0)]>=80)
    if bad.any():
        OUT=np.array([24,16,22],float)
        for y,x in zip(*np.nonzero(bad)):
            c=pal[idx[y,x],:3].astype(float)*.32+OUT*.68
            d=((pal[oc,:3].astype(float)-c)**2).sum(1)
            idx[y,x]=oc[d.argmin()]
    return idx

def save_big(idx,pal,path,W=None,H=None):
    rgba=big(to_rgba(idx,pal))
    if W:
        c=np.zeros((H,W,4),np.uint8); h=min(H,rgba.shape[0]); w=min(W,rgba.shape[1]); c[:h,:w]=rgba[:h,:w]; rgba=c
    Image.fromarray(rgba).save(path,'WEBP',lossless=True,quality=100)
    return rgba
