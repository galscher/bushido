import sys,glob
from PIL import Image
d=sys.argv[1];fs=sorted(glob.glob(d+'/0*.png'));W=195;H=422;per=12
for k in range(0,len(fs),per):
  ch=fs[k:k+per];sh=Image.new('RGB',(W*6,H*((len(ch)+5)//6)),(0,0,0))
  for i,f in enumerate(ch):
    sh.paste(Image.open(f).convert('RGB').resize((W,H)),((i%6)*W,(i//6)*H))
  sh.save(f'{d}/m{k//per}.png')
print(len(fs),[f.split('/')[-1] for f in fs])
