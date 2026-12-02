from common import *
from PIL import ImageDraw
ids=sys.argv[1].split(','); pose=sys.argv[2] if len(sys.argv)>2 else 'idle'
tiles=[]
for cid in ids:
    s=small(load(cid,pose)); t=s.copy(); bg=np.full_like(t,150); bg[...,3]=255; m=t[...,3]>0; bg[m]=t[m]
    im=Image.fromarray(bg).resize((s.shape[1]*2,s.shape[0]*2),Image.NEAREST); d=ImageDraw.Draw(im)
    for v in range(0,max(s.shape),20):
        col=(255,255,0,255) if v%100==0 else (0,255,0,140)
        d.line([(v*2,0),(v*2,im.height)],fill=col,width=1); d.line([(0,v*2),(im.width,v*2)],fill=col,width=1)
        d.text((v*2+2,2),str(v),fill=(255,255,255,255)); d.text((2,v*2+2),str(v),fill=(255,255,255,255))
    d.text((4,im.height-14),cid,fill=(255,255,255,255))
    tiles.append(im)
Wt=sum(t.width+6 for t in tiles); sh=Image.new('RGBA',(Wt,max(t.height for t in tiles)),(40,40,40,255)); x=0
for t in tiles: sh.paste(t,(x,0)); x+=t.width+6
sh.save(f'grid_{pose}.png'); print(sh.size)
