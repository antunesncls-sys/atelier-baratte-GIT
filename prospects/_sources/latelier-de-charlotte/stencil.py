from fontTools.ttLib import TTFont
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.cu2quPen import Cu2QuPen
import pathops,numpy as np,sys
from fontTools.pens.recordingPen import DecomposingRecordingPen
src,out,name=sys.argv[1:4]
f=TTFont(src);gs=f.getGlyphSet();cm=f.getBestCmap();U=f['head'].unitsPerEm
keep=set("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyzàâäéèêëîïôöùûüçÀÂÉÈÊËÎÏÔÙÛÇœŒæ0123456789 .,;:!?'’‘“”«»-–/&()·€+%°×\u00a0\u202f")
W=U*.034
skip=set("iIlj1.,;:!'’‘“”-–/·()|°«»+%×7&€ ïîÏÎrJfL ")
new={}
def col(path,x,w=2):
    b=path.bounds
    p=pathops.Path();q=p.getPen();q.moveTo((x-w,-U));q.lineTo((x-w,2*U));q.lineTo((x+w,2*U));q.lineTo((x+w,-U));q.closePath()
    r=pathops.op(path,p,pathops.PathOp.INTERSECTION);return abs(r.area)/(2*w)
for u,g in cm.items():
    c=chr(u)
    if c not in keep: continue
    p=pathops.Path();gs[g].draw(p.getPen(glyphSet=gs));p.simplify()
    if p.area==0: continue
    if c not in skip:
        x0,_,x1,_=p.bounds
        xs=np.linspace(x0+(x1-x0)*.12,x1-(x1-x0)*.12,46)
        t=np.array([col(p,x) for x in xs])
        cuts=[]
        # minima locaux fins
        for i in range(1,len(xs)-1):
            if t[i]>U*.004 and t[i]<U*.2 and t[i]<=t[i-1] and t[i]<=t[i+1]:
                if all(abs(xs[i]-k[0])>(x1-x0)*.24 for k in cuts): cuts.append((xs[i],t[i]))
                else:
                    for j,k in enumerate(cuts):
                        if abs(xs[i]-k[0])<=(x1-x0)*.24 and t[i]<k[1]: cuts[j]=(xs[i],t[i])
        cuts=sorted(cuts,key=lambda k:k[1])[:2 if c in 'mwMWœŒæ' else 1]
        for x,_ in cuts:
            q=pathops.Path();n=q.getPen();n.moveTo((x-W/2,-U));n.lineTo((x-W/2,2*U));n.lineTo((x+W/2,2*U));n.lineTo((x+W/2,-U));n.closePath()
            p=pathops.op(p,q,pathops.PathOp.DIFFERENCE)
    new[g]=p
# construit une police ttf
from fontTools.fontBuilder import FontBuilder
order=['.notdef']+[g for g in f.getGlyphOrder() if g in set(cm.values()) and any(chr(u) in keep for u in cm if cm[u]==g)]
fb=FontBuilder(U,isTTF=True);fb.setupGlyphOrder(order);fb.setupCharacterMap({u:g for u,g in cm.items() if g in order and chr(u) in keep})
gl={}
for g in order:
    t=TTGlyphPen(None)
    if g in new: new[g].draw(Cu2QuPen(t,U/1000,reverse_direction=False))
    gl[g]=t.glyph()
fb.setupGlyf(gl)
fb.setupHorizontalMetrics({g:(f['hmtx'][g][0] if g in f['hmtx'].metrics else U//2,0) for g in order})
from fontTools.ttLib.tables._g_l_y_f import Glyph
g2=fb.font['glyf'];fb.setupHorizontalMetrics({g:((f['hmtx'][g][0] if g!='.notdef' else U//2),getattr(g2[g],'xMin',0) or 0) for g in order})
h=f['hhea'];fb.setupHorizontalHeader(ascent=h.ascent,descent=h.descent);fb.setupNameTable({'familyName':name,'styleName':'Regular'})
o=f['OS/2'];fb.setupOS2(sTypoAscender=o.sTypoAscender,sTypoDescender=o.sTypoDescender,usWinAscent=o.usWinAscent,usWinDescent=o.usWinDescent);fb.setupPost()
fb.font.flavor='woff2';fb.save(out)
