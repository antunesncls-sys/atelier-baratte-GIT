from PIL import Image,ImageOps,ImageEnhance
S='src/';O='site/i/'
def c(n,box,out,w=None,q=84,sh=None):
    im=Image.open(S+n+'.jpg').convert('RGB').crop(box)
    if w: im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS)
    im.save(O+out+'.webp',quality=q,method=6);print(out,im.size);return im
P=(306,230,1294,970)
for n in 'orange orange2 gris gris2 vert ploum1 ploum2 ploum3'.split(): c(n,P,n)
c('nap',(0,54,716,1133),'nap');c('nap',(724,778,1078,1078),'clous-nap')
c('retro',(0,418,266,770),'directoire');c('retro',(544,778,1080,1133),'medaillons');c('retro',(184,778,536,1133),'bergere')
c('retro',(0,54,446,410),'coussins');c('retro',(836,418,1080,770),'traineau');c('retro',(274,418,828,770),'boutique');c('retro',(454,54,750,410),'coussins2')
c('prie',(0,54,356,1133),'priedieu');c('zafu',(364,54,1040,640),'zafu')
c('j19',(0,54,1020,1133),'clous');c('j20',(0,54,1030,870),'passepoil')
c('j22',(0,54,1020,860),'cannage')
# tissus
def mir(im):
    w,h=im.size;t=Image.new('RGB',(2*w,2*h));t.paste(im,(0,0));t.paste(ImageOps.mirror(im),(w,0));t.paste(ImageOps.flip(im),(0,h));t.paste(ImageOps.flip(ImageOps.mirror(im)),(w,h));return t
def tis(n,box,out,m=True,w=420):
    im=Image.open(S+n+'.jpg').convert('RGB').crop(box)
    if out=='moutarde': im=ImageEnhance.Contrast(im).enhance(1.05)
    if m: im=mir(im)
    im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS) if im.width>w else im
    im.save(O+'t-'+out+'.webp',quality=82,method=6);print(out,im.size)
tis('j18',(500,494,1080,1213),'singes',False,580)
tis('nap',(732,60,1072,400),'terre',True,560)
tis('prie',(368,60,712,560),'tweed',True,560)
tis('j17',(5,560,600,1105),'vega',True,760)
tis('j21',(400,420,815,735),'rayures',True,700)
tis('j23',(790,140,1060,420),'moutarde',True,600)
c('j17',(0,54,1036,1133),'vega17')
Image.open(S+'orange.jpg').convert('RGB').crop((306,270,1294,789)).resize((1200,630),Image.LANCZOS).save(O+'partage.jpg',quality=84)
