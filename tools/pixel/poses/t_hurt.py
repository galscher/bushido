from poses import *
ids=sys.argv[1].split(',')
tiles=[]
for cid in ids:
    s=small(load(cid,'idle')); idx,pal=to_idx(s); L=L_of(cid,idx)
    best=None
    for deg in (int(sys.argv[2]),):
        o=hurt(idx,s,L,np.radians(deg),np.radians(12))
        lost=(idx>=0).sum()-(o>=0).sum()
        if lost<(idx>=0).sum()*0.004: best=(deg,o);break
    if best is None: best=(5,o)
    o=cleanup(best[1],pal,idx)
    print(cid,best[0])
    for im in (idx,o):
        t=to_rgba(im,pal); bg=np.full_like(t,128); bg[...,3]=255; m=t[...,3]>0; bg[m]=t[m]; tiles.append(Image.fromarray(bg))
Wt=sum(t.width+6 for t in tiles); sh=Image.new('RGBA',(Wt,max(t.height for t in tiles)),(60,60,60,255)); x=0
for t in tiles: sh.paste(t,(x,0)); x+=t.width+6
sh=sh.resize((sh.width*2,sh.height*2),Image.NEAREST); sh.save('t_hurt.png')
