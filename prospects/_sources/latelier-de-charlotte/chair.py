import math
T=[ # id, nom, fond, encre(texte), passepoil, img w,h, scale back, scale seat, dx,dy seat
('singes','Toile imprimée, singes','#e8852c','#17120f','#17120f',580,719,.66,.95,0,400),
('terre','Moka, terre cuite','#efb9b0','#17120f','#a8481f',560,560,.42,.42,0,0),
('vega','Vega, chartreuse','#d92a63','#17120f','#b59a4a',760,696,.36,.36,20,0),
('tweed','Coco, galet','#e4402f','#17120f','#17120f',560,814,.36,.36,0,0),
('rayures','Rayures bleues','#8fb3cf','#17120f','#1e3f6e',700,531,.62,.62,0,0),
('moutarde','Velours moutarde','#1d5a73','#f6f1f0','#e8852c',600,622,.6,.6,0,0),
]
def q(p0,p1,p2,t): return tuple((1-t)**2*a+2*t*(1-t)*b+t*t*c for a,b,c in zip(p0,p1,p2))
SEAT="M212 706Q400 668 588 706Q640 760 668 812Q400 884 132 812Q160 760 212 706Z"
OV='<ellipse cx="400" cy="318" rx="166" ry="212"/>'
def arc(rx,ry,a0,a1,w):
    # anneau partiel (pochoir)
    f=lambda r,s,a:(400+r*math.cos(math.radians(a)),318+s*math.sin(math.radians(a)))
    x0,y0=f(rx,ry,a0);x1,y1=f(rx,ry,a1);x2,y2=f(rx-w,ry-w,a1);x3,y3=f(rx-w,ry-w,a0)
    return f'M{x0:.1f} {y0:.1f}A{rx} {ry} 0 0 1 {x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}A{rx-w} {ry-w} 0 0 0 {x3:.1f} {y3:.1f}Z'
def mirror(d): return f'<path d="{d}"/><path d="{d}" transform="translate(800)scale(-1 1)"/>'
def chair(cur='singes'):
    pats=''
    for i,n,_,_,_,w,h,s,s2,dx,dy in T:
        pats+=f'<pattern id="b-{i}" patternUnits="userSpaceOnUse" width="{w}" height="{h}" patternTransform="translate({222 if i=="singes" else 400-w*s/2:.0f} {100 if i=="singes" else 318-h*s/2:.0f})scale({s})"><image href="/i/t-{i}.webp" width="{w}" height="{h}" preserveAspectRatio="none"/></pattern>'
        pats+=f'<pattern id="s-{i}" patternUnits="userSpaceOnUse" width="{w}" height="{h}" patternTransform="translate({400-w*s2/2-dx*.3:.0f} {700-dy*s2*.72:.0f})scale({s2} {s2*.72:.3f})"><image href="/i/t-{i}.webp" width="{w}" height="{h}" preserveAspectRatio="none"/></pattern>'
    nails=''
    N=27
    for k in range(N):
        x,y=q((136,822),(400,893),(664,822),k/(N-1))
        nails+=f'<circle style="--k:{k}" cx="{x:.1f}" cy="{y:.1f}" r="8.6"/>'
    ring=''.join(arc(206,254,a,b,26) for a,b in((-82,-8),(-4,58),(62,86.5),(93.5,118),(122,184),(188,262)))
    wood=f'<path d="{ring}"/>'
    # noeud sculpte
    wood+=mirror('M394 52C388 34 366 22 338 24C346 40 366 52 394 56Z')+mirror('M330 30C306 34 284 48 274 68C298 66 322 54 336 40Z')+'<path d="M400 14C412 26 412 40 400 50C388 40 388 26 400 14Z"/>'
    # montants dossier
    wood+=mirror('M322 556L346 566L336 676L306 680Z')
    # accotoirs : manchette + console
    wood+=mirror('M196 404C160 400 132 414 112 436L120 446C142 428 168 420 194 428Z')
    wood+=mirror('M94 450C76 460 70 482 84 496C96 506 114 500 116 486C122 526 112 574 105 616C99 656 116 694 150 722L172 704C146 680 134 652 140 620C150 572 158 516 140 470C130 450 110 442 94 450Z')
    # ceinture
    wood+='<path d="M196 858Q296 881 394 882L394 914Q290 912 196 886Z"/><path d="M406 882Q504 881 604 858L604 886Q510 912 406 914Z"/>'
    wood+=mirror('M124 836L188 855L188 912L124 912Z')
    # pieds avant fuseles, canneles
    wood+=mirror('M122 920L190 920L184 938L128 938Z')+mirror('M130 945L145 945L149 1096L143 1096Z')+mirror('M150 945L163 945L160 1096L153 1096Z')+mirror('M168 945L182 945L170 1096L164 1096Z')+mirror('M142 1102L171 1102L167 1122L146 1122Z')
    # pieds arriere
    wood+=mirror('M232 903L262 908L254 1040L240 1040Z')
    pads=''
    layer=lambda c,i:f'<g class="{c}"><ellipse cx="400" cy="318" rx="166" ry="212" fill="url(#b-{i})"/><path d="{SEAT}" fill="url(#s-{i})"/><path d="M118 432C146 410 176 402 197 406L197 384C160 380 120 396 98 420C92 432 106 440 118 432Z" fill="url(#b-{i})"/><path transform="translate(800)scale(-1 1)" d="M118 432C146 410 176 402 197 406L197 384C160 380 120 396 98 420C92 432 106 440 118 432Z" fill="url(#b-{i})"/></g>'
    return f'''<svg class="siege" viewBox="50 10 700 1124" role="img" aria-label="Fauteuil médaillon dessiné au pochoir, garni du tissu choisi"><defs>{pats}
<radialGradient id="om" cx=".42" cy=".34" r=".75"><stop offset="0" stop-color="#fff" stop-opacity=".22"/><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#1a0a05" stop-opacity=".5"/></radialGradient>
<linearGradient id="os" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1a0a05" stop-opacity=".42"/><stop offset=".3" stop-color="#000" stop-opacity="0"/><stop offset=".62" stop-color="#fff" stop-opacity=".12"/><stop offset="1" stop-color="#1a0a05" stop-opacity=".5"/></linearGradient>
<radialGradient id="cl" cx=".36" cy=".3" r=".8"><stop offset="0" stop-color="#fff3c4"/><stop offset=".4" stop-color="#c39a45"/><stop offset="1" stop-color="#4d3510"/></radialGradient>
<clipPath id="ouv"><circle cx="400" cy="812" r="0"/></clipPath></defs>
<g class="bois">{wood}</g>
{layer('cur',cur)}<g clip-path="url(#ouv)">{layer('nxt',cur)}</g>
<g style="mix-blend-mode:multiply"><ellipse cx="400" cy="318" rx="166" ry="212" fill="url(#om)"/><path d="{SEAT}" fill="url(#os)"/></g>
<g class="pp" fill="none"><ellipse cx="400" cy="318" rx="173.5" ry="219.5"/><ellipse cx="400" cy="318" rx="168" ry="214"/></g>
<g class="clous" fill="url(#cl)">{nails}</g></svg>'''
