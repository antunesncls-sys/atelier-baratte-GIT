from PIL import Image
S='/tmp/claude-tool-results/8254ea36-72ea-5220-a5f4-8e1b1be2d35f/mcp-OpenSEO-blob-'
o=lambda n:Image.open(S+n+'.jpg').convert('RGB')
def sv(im,n,w,q=82):
    if im.width>w: im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS)
    im.save('site/img/'+n+'.webp',quality=q,method=6); print(n,im.size)
t=o('1798246156246-7z0rqq-93272197').crop((4,6,2737,3648))
sv(t,'tartelette-poire',2700,80); sv(t,'tartelette-poire-m',1200)
sv(o('1798246096993-zz5ho0-7758ebcb'),'tartelette-dessus',1600)
b=o('1798246065740-4eh0kc-7f1b5057'); print(b.size); sv(b,'buches',1206,86)
sv(o('1798246071373-m7181m-e05da7ee'),'chocolat',1217)
sv(o('1798246013558-ppp1zs-19fcb3fb').crop((0,56,1440,1852)),'tartelettes',1440)
sv(o('1798246017013-usv7em-db1aaa9f').crop((0,56,1440,1852)),'marguerites',1440)
sv(o('1798246025666-ovr7jg-0c98a691').crop((0,56,790,850)),'roses',790)
h=t.crop((0,950,2733,950+1435)); h.resize((1200,630)).save('site/img/partage.jpg',quality=84)
