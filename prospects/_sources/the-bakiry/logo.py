import numpy as np, potrace, sys
from PIL import Image
im=Image.open(sys.argv[1]).convert('L')
W=4
im=im.resize((1080*W,1080*W),Image.LANCZOS)
a=np.asarray(im)
def trace(box,thr):
    x0,y0,x1,y1=[v*W for v in box]
    m=a[y0:y1,x0:x1]>=thr
    p=potrace.Bitmap(m).trace(turdsize=30,alphamax=1.1,opttolerance=.4)
    d=''
    f=lambda q:f'{(q.x+x0)/W:.2f} {(q.y+y0)/W:.2f}'
    for c in p:
        d+='M'+f(c.start_point)
        for s in c.segments:
            d+= ('L'+f(s.c)+'L'+f(s.end_point)) if s.is_corner else ('C'+f(s.c1)+' '+f(s.c2)+' '+f(s.end_point))
        d+='Z'
    return d
mot=trace((80,465,985,750),175); gat=trace((335,280,830,435),185)
mk=lambda vb,ds:f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" fill="currentColor" fill-rule="evenodd">'+''.join(f'<path d="{d}"/>' for d in ds)+'</svg>'
open('logo-mot.svg','w').write(mk('84 470 892 275',[mot]))
open('logo.svg','w').write(mk('84 282 892 463',[gat,mot]))
print(len(mot),len(gat))
