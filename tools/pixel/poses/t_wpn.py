from weapon import *
tiles=[]
def tile(a,pal):
    t=to_rgba(a,pal); bg=np.full_like(t,128); bg[...,3]=255; m=t[...,3]>0; bg[m]=t[m]; return Image.fromarray(bg)
for cid in sys.argv[1].split(','):
    s=small(load(cid,'idle')); idx,pal=to_idx(s)
    body,layers,hm=split(cid,idx,s)
    tiles.append(tile(idx,pal)); tiles.append(tile(body,pal))
    for l in layers: tiles.append(tile(l['idx'],pal))
Wt=sum(t.width+6 for t in tiles); sh=Image.new('RGB',(Wt,max(t.height for t in tiles)),(40,40,40)); x=0
for t in tiles: sh.paste(t,(x,0)); x+=t.width+6
sh=sh.resize((sh.width*int(sys.argv[2]),sh.height*int(sys.argv[2])),Image.NEAREST); sh.save('t_wpn.png'); print(sh.size)
