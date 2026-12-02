from weapon import *
out=[]
for cid in sys.argv[2].split(','):
    s=small(load(cid,'idle')); idx,pal=to_idx(s); body,layers,hm=split(cid,idx,s)
    m=np.zeros(idx.shape,bool)
    for l in layers: m|=l['idx']>=0
    ys,xs=np.nonzero(m); y0,y1,x0,x1=max(0,ys.min()-10),ys.max()+10,max(0,xs.min()-5),xs.max()+5
    def tile(a):
        t=to_rgba(a,pal)[y0:y1,x0:x1]; bg=np.full_like(t,128); bg[...,3]=255; mm=t[...,3]>0; bg[mm]=t[mm]; return Image.fromarray(bg)
    comb=np.full(idx.shape,-1)
    for l in layers: comb=np.where(l['idx']>=0,l['idx'],comb)
    ts=[tile(idx),tile(body),tile(comb)]
    sh=Image.new('RGB',(sum(t.width+3 for t in ts),ts[0].height),(255,0,255)); x=0
    for t in ts: sh.paste(t,(x,0)); x+=t.width+3
    out.append(sh)
S_=Image.new('RGB',(max(o.width for o in out),sum(o.height+6 for o in out)),(0,0,0)); y=0
for o in out: S_.paste(o,(0,y)); y+=o.height+6
k=float(sys.argv[3]); S_=S_.resize((int(S_.width*k),int(S_.height*k)),Image.NEAREST); S_.save(sys.argv[1]); print(S_.size)
