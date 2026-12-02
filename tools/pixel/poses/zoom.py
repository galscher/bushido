from common import *
from PIL import ImageDraw
# args: out.png  cid:x0:y0:x1:y1 ...   (small coords), 3x, 10px grid
out=sys.argv[1]; tiles=[]
for spec in sys.argv[2:]:
    cid,x0,y0,x1,y1=spec.split(':'); x0,y0,x1,y1=map(int,(x0,y0,x1,y1))
    pose='idle'
    if '/' in cid: cid,pose=cid.split('/')
    s=small(load(cid,pose))[y0:y1,x0:x1]; bg=np.full_like(s,150); bg[...,3]=255; m=s[...,3]>0; bg[m]=s[m]
    k=3; im=Image.fromarray(bg).resize((s.shape[1]*k,s.shape[0]*k),Image.NEAREST); d=ImageDraw.Draw(im)
    for v in range((x0//10)*10,x1,10):
        if v<x0: continue
        d.line([((v-x0)*k,0),((v-x0)*k,im.height)],fill=(255,255,0) if v%50==0 else (0,200,0),width=1)
        if v%20==0: d.text(((v-x0)*k+1,1),str(v),fill=(255,255,255))
    for v in range((y0//10)*10,y1,10):
        if v<y0: continue
        d.line([(0,(v-y0)*k),(im.width,(v-y0)*k)],fill=(255,255,0) if v%50==0 else (0,200,0),width=1)
        if v%20==0: d.text((1,(v-y0)*k+1),str(v),fill=(255,255,255))
    d.text((4,im.height-12),cid,fill=(255,255,0))
    tiles.append(im)
Wt=sum(t.width+6 for t in tiles); sh=Image.new('RGB',(Wt,max(t.height for t in tiles)),(40,40,40)); x=0
for t in tiles: sh.paste(t,(x,0)); x+=t.width+6
sh.save(out); print(sh.size)
