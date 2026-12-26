from PIL import Image,ImageFilter
import numpy as np
L=Image.LANCZOS;s=Image.open('croquis.jpg').convert('L');W,H=s.size;S=2
g=np.asarray(s.resize((W*S,H*S),L).filter(ImageFilter.GaussianBlur(.7))).astype(np.int32)
al=np.clip((205-g)*255//(205-95),0,255).astype(np.uint8)
m=np.ones_like(al,bool); m[:445*S]=False; m[350*S:445*S,605*S:700*S]=True
al[~m]=0; al[1765*S:]=0
x0,y0,x1,y1=[k*S for k in(218,980,562,1082)]
en=np.zeros_like(al); en[y0:y1,x0:x1]=np.clip((g[y0:y1,x0:x1]-110)*255//80,0,255); al[y0:y1,x0:x1]=0
b=[k*S for k in(228,990,552,1070)]; k=np.zeros_like(en,bool); k[b[1]:b[3],b[0]:b[2]]=True; en[~k]=0
for a,c,n,q in((al,(242,230,207),'facade',45),(en,(246,212,120),'enseigne',50)):
    im=Image.new('RGBA',(W*S,1420*S),c+(0,)); im.putalpha(Image.fromarray(a[340*S:1760*S])); im.save(f'site/i/{n}.webp',quality=q,method=6,alpha_quality=55)
