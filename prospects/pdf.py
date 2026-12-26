"""PDF de présentation, au modèle commun livrables/modele-pdf (11 pages). Usage : python3 pdf.py puis node pdf.js"""
import os,re,sys
ICI=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,ICI)
from pdf_data import D
src=open(f'{ICI}/../livrables/modele-pdf/gen.py').read();src=src[src.index("CSS='''"):]
tr=f'{ICI}/.pdf';os.makedirs(f'{tr}/out',exist_ok=True);os.chdir(tr)
open('names.txt','w').close()
def fonte(n):
    f=n.lower().replace(' ','-');x=f'../moteur/fonts/{f}'
    c=f'@font-face{{font-family:"{n}";src:url({x}.woff2);font-weight:100 900}}'
    if os.path.exists(f'{x}-italic.woff2'): c+=f'@font-face{{font-family:"{n}";src:url({x}-italic.woff2);font-weight:100 900;font-style:italic}}'
    return c
S={k:{**v,'gf':''} for k,v in D.items()}
src=re.sub(r'<link rel=stylesheet href=.*?><style>','<style>{fonte(s["font"])+fonte(s["body"])}',src)
import qrcode,qrcode.image.svg,html
src=src.replace('-d-{a}.jpg','-d-{"hero" if a=="accueil" else a}.jpg')
import shutil;shutil.copy(f'{ICI}/../livrables/modele-pdf/logo.png','logo.png')
exec(src)
