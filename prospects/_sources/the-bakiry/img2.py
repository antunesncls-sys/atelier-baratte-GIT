from PIL import Image
S='/tmp/claude-tool-results/8254ea36-72ea-5220-a5f4-8e1b1be2d35f/mcp-OpenSEO-blob-'
for n,o in [('1798246146527-wci6ln-3a19435e','brunch'),('1798246149497-olh5co-b32438e4','carrot-cake'),('1798246152192-fhezk8-ae608550','matcha')]:
    im=Image.open(S+n+'.jpg').convert('RGB').crop((463,617,1037,1383)); im.save(f'site/img/{o}.webp',quality=88,method=6)
