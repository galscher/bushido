from weapon import *
cid=sys.argv[1]; x0,y0,x1,y1=map(int,sys.argv[2:6])
s=small(load(cid,'idle')); idx,pal=to_idx(s); body,layers,hm=split(cid,idx,s)
def tile(a):
    t=to_rgba(a,pal)[y0:y1,x0:x1]; bg=np.full_like(t,128); bg[...,3]=255; m=t[...,3]>0; bg[m]=t[m]; return Image.fromarray(bg)
ts=[tile(idx),tile(body)]+[tile(l['idx']) for l in layers]
sh=Image.new('RGB',(ts[0].width,sum(t.height+3 for t in ts)),(255,0,255)); y=0
for t in ts: sh.paste(t,(0,y)); y+=t.height+3
sh.resize((sh.width*4,sh.height*4),Image.NEAREST).save('zl.png')
