import json,os,html,math
import sys;sys.path.insert(0,'/tmp/w3')
from chair import chair,T
R='/tmp/w3/site/';B='https://latelier-de-charlotte-maquette.netlify.app'
TEL='06 64 36 06 54';T4='+33664360654';ML='latelier2charlotte@gmail.com'
G='https://www.google.com/maps?cid=11457426386175109593';IG='https://www.instagram.com/latelierdecharlottel/'
def pink(n=11,d=3.4):
    p=[];st=(100-2*d)/n
    for i in range(n): p+=[(d+i*st,d),(d+(i+.5)*st,0)]
    for i in range(n): p+=[(100-d,d+i*st),(100,d+(i+.5)*st)]
    for i in range(n): p+=[(100-d-i*st,100-d),(100-d-(i+.5)*st,100)]
    for i in range(n): p+=[(d,100-d-i*st),(0,100-d-(i+.5)*st)]
    return 'polygon('+','.join(f'{x:.2f}% {y:.2f}%' for x,y in p)+')'
CSS='''@font-face{font-family:Pochoir;src:url(/f/pochoir.woff2)format("woff2");font-display:swap}
@font-face{font-family:Familjen;src:url(/f/familjen.woff2)format("woff2");font-weight:400 700;font-display:swap}
@font-face{font-family:Familjen;src:url(/f/familjen-i.woff2)format("woff2");font-style:italic;font-weight:400 700;font-display:swap}
:root{--encre:#17120f;--mur:#eeebec;--orange:#e8852c;--fuchsia:#d92a63;--rouge:#e4402f;--petrole:#1d5a73;--fond:#e8852c;--txt:#17120f;--pp:#17120f;--m:clamp(20px,4vw,64px);--e:cubic-bezier(.2,.8,.2,1)}
*{box-sizing:border-box}html{scroll-behavior:smooth;scroll-padding-top:80px;-webkit-text-size-adjust:100%}
body{margin:0;background:var(--mur);color:var(--encre);font:400 18px/1.5 Familjen,system-ui,sans-serif;overflow-x:clip}
img,svg{display:block;max-width:100%}img{height:auto}a{color:inherit;text-underline-offset:.2em;text-decoration-thickness:1px}p{margin:0;text-wrap:pretty}
h1,h2,h3{font-family:Pochoir,serif;font-weight:400;line-height:.98;margin:0;text-wrap:balance;letter-spacing:.002em}
h2{font-size:clamp(44px,7vw,112px)}button,input{font:inherit;color:inherit}
:focus-visible{outline:3px solid currentColor;outline-offset:3px}
.saut{position:absolute;left:-999px}.saut:focus{left:12px;top:12px;background:#fff;padding:10px;z-index:99}
.btn{display:inline-flex;align-items:center;min-height:54px;padding:0 26px;background:var(--encre);color:#f6f1f0;text-decoration:none;font-weight:600;border:0;cursor:pointer;transition:transform .25s var(--e)}.btn:hover{transform:translateY(-3px)}
.haut{position:absolute;inset:0 0 auto;z-index:5;display:flex;justify-content:space-between;gap:20px;align-items:center;padding:22px var(--m);color:var(--txt);font-weight:600;font-size:17px}
.haut a{text-decoration:none}.haut nav{display:flex;gap:clamp(16px,2.4vw,36px)}.haut nav a:hover{text-decoration:underline}.haut .nom{font:400 22px/1 Pochoir}
/* ouverture */
.hero{position:relative;min-height:100svh;background:var(--mur);color:var(--txt);overflow:hidden;isolation:isolate}
.hero .aplat{position:absolute;inset:0;background:var(--fond);z-index:-2}.hero .aplat.b{clip-path:circle(0 at 70% 74%);z-index:-1}
.hero .in{min-height:100svh;display:grid;grid-template-columns:minmax(0,1.16fr) minmax(0,1fr);column-gap:2vw;padding:88px var(--m) 34px;max-width:1720px;margin:auto}
.hero h1{align-self:end;font-size:min(11vw,23svh,196px);line-height:.88}.hero h1 span{display:block}.hero h1 small{display:block;font:600 clamp(18px,1.6vw,24px)/1.35 Familjen;margin:1.5em 0 0;letter-spacing:0}
.hero .bas{grid-column:1;align-self:end;display:flex;gap:28px;align-items:end;flex-wrap:wrap;padding-top:26px}
.hero .bas p{max-width:25em}
.piece{grid-column:2;grid-row:1/3;display:grid;grid-template-columns:minmax(0,1fr) 74px;gap:18px;align-items:end;justify-items:center;height:calc(100svh - 104px);min-height:480px}
.siege{height:100%;min-height:0;width:100%;max-height:calc(100svh - 104px)}
.bois{fill:var(--encre)}.pp{stroke:var(--pp);stroke-width:4.6;transition:stroke .5s}
.clous circle{transform-box:fill-box;transform-origin:center}
.tape .clous circle{animation:clou .2s calc(var(--k)*26ms + var(--dl,.35s)) both cubic-bezier(.3,0,.6,1.4)}@keyframes clou{from{transform:scale(3) translateY(-8px);opacity:0}}
.nuancier{display:flex;flex-direction:column;gap:12px;align-self:center;list-style:none;margin:0;padding:0}
.nuancier button{width:74px;height:74px;border:0;padding:0;cursor:pointer;background:center/150%;clip-path:PINK;transition:transform .35s var(--e);display:block}
.nuancier button:hover{transform:rotate(-5deg)}.nuancier [aria-pressed=true]{transform:translateX(-16px) rotate(-7deg) scale(1.1)}
.quel{font-weight:600;font-size:16px;line-height:1.25;text-align:right;position:absolute;top:calc(100% + 14px);right:0;width:130px}.choix{position:relative;align-self:center}
/* ploum */
.nu{height:340vh;background:var(--mur)}.nu .col{position:sticky;top:0;height:100svh;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.5fr);gap:4vw;align-items:center;padding:40px var(--m);max-width:1720px;margin:auto}
.nu .mots{display:grid}.nu .mots>div{grid-area:1/1;opacity:0;transform:translateY(26px);transition:opacity .35s,transform .6s var(--e);pointer-events:none}.nu .mots>div.on{opacity:1;transform:none}
.nu h3{font-size:clamp(56px,8.6vw,148px);margin-bottom:.25em}.nu .mots p{max-width:24em;font-size:20px}
.nu figure{margin:0;position:relative;aspect-ratio:988/740;max-width:988px;width:100%;overflow:hidden}.nu figure img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.nu figure img:nth-child(2){clip-path:inset(0 0 0 calc(100% - var(--a,0)*100%))}.nu figure img:nth-child(3){clip-path:inset(0 0 0 calc(100% - var(--b,0)*100%))}
.fil{position:absolute;top:0;bottom:0;width:9px;margin-left:-5px;background:linear-gradient(90deg,var(--fuchsia) 44%,#8c1239 44% 56%,var(--fuchsia) 56%)}
.nu h2{font-size:18px;font-family:Familjen;font-weight:600;line-height:1.4;margin-bottom:26px;letter-spacing:0}
/* realisations */
.sortis{padding:clamp(90px,11vw,190px) var(--m) clamp(70px,8vw,130px);max-width:1720px;margin:auto}
.sortis h2{max-width:8em;margin-bottom:.7em}
.mur{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));column-gap:clamp(16px,2.4vw,40px);row-gap:clamp(44px,5.4vw,96px);align-items:end}
.mur figure{margin:0}.mur img{width:100%}.mur figcaption{padding-top:12px;font-size:17px;line-height:1.4;max-width:26em}.e7 img{max-width:356px}.mur b{display:block;font-weight:700}
.e1{grid-column:1/8}.e2{grid-column:9/13;}.e3{grid-column:1/4}.e4{grid-column:5/9}.e5{grid-column:9/12}.e6{grid-column:6/13}.e7{grid-column:1/5;align-self:center}.e8{grid-column:1/4}.e9{grid-column:4/8}.e10{grid-column:9/13}
.dev{overflow:hidden}.dev img{transition:clip-path 1.1s var(--e),transform 1.3s var(--e)}.js .dev:not(.vu) img{clip-path:inset(0 0 100% 0);transform:scale(1.06)}
/* finitions */
.fin{background:var(--ffond,#d92a63);color:var(--ftxt,#17120f);transition:background .5s,color .5s;padding:clamp(80px,9vw,150px) 0}
.fin .in{max-width:1720px;margin:auto;padding:0 var(--m);display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,1fr);gap:clamp(40px,6vw,110px);align-items:start}
.fin h2{margin-bottom:.4em}.fin .lead{font-size:20px;max-width:30em;margin-bottom:40px}
.gans{list-style:none;padding:0;margin:0}.gans button{display:grid;grid-template-columns:8.2em 1fr;align-items:center;gap:18px;width:100%;background:none;border:0;padding:0;min-height:44px;text-align:left;cursor:pointer;font-weight:600}
.gans i{display:block;height:20px;border-radius:10px;background:repeating-linear-gradient(105deg,#fff0 0 3px,#0002 3px 5px),linear-gradient(#fff3,#0000 30%,#0003 47%,#0009 50%,#fff3 53%,#0000 78%,#0004),var(--c);box-shadow:0 2px 0 #0003;transform-origin:0 50%;transition:transform .6s var(--e)}
.js .fin:not(.vu) .gans i{transform:scaleX(0)}.fin .gans li{--d:calc(var(--k)*55ms)}.js .fin.vu .gans i{transition-delay:var(--d)}.gans button:hover i{transform:scaleX(1.03)}
.fin figure{margin:0}.fin figcaption{padding-top:12px;font-size:17px}.fin .cl2{margin:40px 0 0 22%}
/* prix */
.prix{padding:clamp(90px,11vw,180px) var(--m);max-width:1720px;margin:auto;display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,1fr);gap:clamp(36px,6vw,110px);align-items:end}
.prix .gros{font:400 clamp(70px,13.4vw,240px)/.86 Pochoir}.prix .gros small{font:600 20px/1.4 Familjen;display:block;margin-top:22px}
.prix h2{font-size:clamp(34px,3.6vw,58px);margin-bottom:.6em}.prix dl{margin:28px 0 0}.prix dl div{display:flex;justify-content:space-between;gap:20px;padding:14px 0;border-top:2px solid}.prix dt{font-weight:600}.prix dd{margin:0;text-align:right;white-space:nowrap}
/* avis */
.avis{background:var(--petrole);color:#f6f1f0;padding:clamp(80px,9vw,150px) var(--m)}.avis .in{max-width:1592px;margin:auto}
.avis .tete{display:flex;align-items:center;gap:clamp(24px,4vw,64px);flex-wrap:wrap}.carte{display:inline-grid;place-items:center;font:400 clamp(90px,15vw,250px)/1 Pochoir;color:var(--encre);width:1.02em;height:1.2em;background:var(--c);transform:rotate(var(--r))}
.avis h2{font-size:clamp(38px,5.4vw,88px);flex:1;min-width:min(100%,6em)}
.avis .in>p{margin-top:40px;border-top:2px solid;padding-top:20px}.dits{columns:3 300px;column-gap:clamp(28px,4vw,70px);margin-top:clamp(50px,6vw,100px)}.dits blockquote{break-inside:avoid;margin:0 0 44px;font-size:20px;line-height:1.45}.dits footer{font-size:16px;margin-top:10px;opacity:.85}
/* demande */
.dem{background:var(--orange);padding:clamp(80px,9vw,150px) var(--m)}.dem .in{max-width:1592px;margin:auto;display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,1fr);gap:clamp(40px,6vw,110px);align-items:start}
.dem h2{grid-column:1/-1}.dem fieldset{border:0;margin:0 0 30px;padding:0}.dem legend,.dem label.l{font-weight:700;padding:0;margin-bottom:12px;display:block}
.puces{display:flex;flex-wrap:wrap;gap:10px}.puces label{cursor:pointer}.puces input{position:absolute;opacity:0}.puces span{display:flex;align-items:center;min-height:46px;padding:0 18px;border:2px solid var(--encre);font-weight:600;transition:background .2s,color .2s}.puces input:checked+span{background:var(--encre);color:#f6f1f0}.puces input:focus-visible+span{outline:3px solid;outline-offset:3px}
.dem input[type=text]{width:100%;max-width:22em;height:52px;border:0;border-bottom:3px solid var(--encre);background:#fff4;padding:0 14px}
.mot{background:#f6f1f0;padding:34px 32px 30px;clip-path:PINKL;position:sticky;top:30px}.mot p{white-space:pre-line;min-height:9.4em}.mot .envoi{display:flex;flex-wrap:wrap;gap:12px;margin-top:24px}.mot .btn.c{background:var(--fuchsia);color:#17120f}.mot small{display:block;margin-top:16px;font-size:16px}
/* questions + contact */
.faq{max-width:1720px;margin:auto;padding:clamp(80px,9vw,150px) var(--m);display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.7fr);gap:clamp(30px,5vw,90px)}
.faq h2{font-size:clamp(42px,5vw,84px)}.faq details{border-top:2px solid}.faq details:last-child{border-bottom:2px solid}.faq summary{cursor:pointer;list-style:none;font-weight:700;font-size:21px;line-height:1.35;padding:20px 40px 20px 0;position:relative}.faq summary::-webkit-details-marker{display:none}.faq summary:after{content:"";position:absolute;right:6px;top:29px;width:14px;height:14px;border-radius:50%;background:radial-gradient(circle at 36% 30%,#fff3c4,#c39a45 40%,#4d3510);transition:transform .3s var(--e)}.faq [open] summary:after{transform:scale(1.7)}.faq details p{padding:0 40px 24px 0;max-width:40em}
.num{padding:clamp(70px,8vw,130px) var(--m) 60px;background:var(--mur);max-width:1720px;margin:auto}.num h2{font-size:clamp(34px,4.4vw,72px);margin-bottom:.7em}
.tel{display:grid;grid-template-columns:repeat(10,1fr);text-decoration:none;gap:clamp(3px,.5vw,9px)}.tel span{display:grid;place-items:center;aspect-ratio:.86;background:var(--c);font:400 clamp(40px,8.6vw,146px)/1 Pochoir;transition:transform .5s var(--e);transform:rotate(var(--r))}.tel:hover span{transform:rotate(calc(var(--r)*-1)) translateY(-4px)}
.js .tel:not(.vu) span{transform:translateY(60%) rotate(20deg);opacity:0}.tel span{transition-delay:calc(var(--k)*40ms)}
.adr{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:30px;margin-top:54px}.adr b{display:block}
.pied{padding:26px var(--m) 30px;display:flex;flex-wrap:wrap;gap:8px 30px;font-size:16px;max-width:1720px;margin:auto}
.barre{display:none}
/* pages */
.ph{background:var(--fond);padding:130px var(--m) 60px}.ph .in{max-width:1592px;margin:auto;display:grid;grid-template-columns:minmax(0,1.5fr) minmax(0,1fr);gap:clamp(30px,5vw,90px);align-items:end}.ph h1{font-size:clamp(50px,8.4vw,142px);line-height:.92}.ph .c{font-size:21px}.ph .c .btn{margin-top:24px}
.txt{max-width:1592px;margin:auto;padding:clamp(70px,8vw,130px) var(--m);display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:clamp(50px,6vw,100px) clamp(16px,2.4vw,40px);align-items:start}.txt h2{font-size:clamp(36px,4.4vw,72px);margin-bottom:.5em}.txt p+p{margin-top:1em}.txt .g{grid-column:1/7}.txt .d{grid-column:8/13}.txt .w{grid-column:1/13}.txt figure{margin:0}.txt figcaption{padding-top:10px;font-size:17px}.txt img{width:100%}
.cote{display:flex;gap:28px;align-items:flex-end}.cote img{flex:1 1 auto;min-width:0}.cote figcaption{flex:0 0 14em}.etapes{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,1fr);gap:clamp(20px,3vw,50px);counter-reset:e}.etapes li{counter-increment:e}.etapes li:before{content:counter(e);display:grid;place-items:center;width:1.02em;height:1.18em;font:400 74px/1 Pochoir;background:var(--c);transform:rotate(var(--r));margin-bottom:20px}.etapes b{display:block;font-size:21px}
@media(max-width:900px){body{font-size:17px}.haut{padding:16px var(--m)}.haut nav a:not(.t){display:none}.haut a{white-space:nowrap}.haut .nom{font-size:19px}.haut{gap:10px}
.hero .in{grid-template-columns:1fr;grid-template-rows:auto auto 1fr;padding:66px var(--m) 78px;row-gap:0}
.hero h1{font-size:min(18.2vw,15svh);line-height:.88;align-self:start}.hero h1 small{font-size:17px;margin-top:.8em}.hero h1 .a{font-size:.8em}
.piece{grid-column:1;grid-row:3;height:auto;min-height:0;align-self:stretch;grid-template-columns:minmax(0,1fr) 58px;gap:8px;padding-top:12px;align-items:stretch}.siege{height:calc(100svh - 66px - 78px - min(32vw,27svh) - 78px);min-height:250px}
.nuancier{gap:7px;align-self:center}.nuancier button{width:min(54px,6.6svh);height:min(54px,6.6svh)}.nuancier [aria-pressed=true]{transform:translateX(-8px) rotate(-7deg) scale(1.08)}
.hero .bas{display:none}.quel{display:none}
.nu{height:300vh}.nu .col{grid-template-columns:1fr;align-content:center;gap:26px;padding:20px 0}.nu .mots,.nu h2{padding:0 var(--m)}.nu h3{font-size:19vw}.nu .mots p{font-size:18px}.nu .col>div{order:2}
.mur{column-gap:14px}.mur .e1,.mur .e6{grid-column:1/13;margin:0 calc(var(--m)*-1)}.e1 figcaption,.e6 figcaption{padding-left:var(--m);padding-right:var(--m)}.e2{grid-column:3/13}.e3{grid-column:1/6}.e4{grid-column:6/13}.e5{grid-column:1/8}.e7{grid-column:4/13}.e8{grid-column:1/6}.e9{grid-column:6/13}.e10{grid-column:1/10}
.fin .in,.prix,.dem .in,.faq,.ph .in{grid-template-columns:minmax(0,1fr)}.gans button{grid-template-columns:6.6em 1fr}.prix .gros{font-size:21vw}.mot{position:static;padding:30px 24px}
.tel{grid-template-columns:repeat(5,1fr);gap:7px}.tel span{font-size:17vw}.adr{grid-template-columns:1fr}.pied{padding-bottom:96px}
.barre{display:grid;grid-template-columns:1fr 1.35fr;position:fixed;inset:auto 0 0;z-index:20;height:58px;padding-bottom:0;font-weight:700}.barre a{display:grid;place-items:center;text-decoration:none;background:var(--encre);color:#f6f1f0}.barre a+a{background:#f6f1f0;color:var(--encre)}
.txt .g,.txt .d{grid-column:1/13}.cote{display:block}.etapes{grid-template-columns:1fr 1fr}.etapes li:before{font-size:56px}.ph{padding-top:100px}}
@media(max-width:900px) and (min-width:600px){.hero h1{font-size:min(17vw,14svh)}.siege{height:50svh}.nuancier button{width:58px;height:58px}}
@media(max-width:350px){.haut .nom{font-size:16px}.haut a{font-size:15px}}
@media(prefers-reduced-motion:reduce){*,*:before,*:after{animation:none!important;transition:none!important}html{scroll-behavior:auto}}
'''.replace('PINKL','polygon('+','.join([f'{i*2.5+ (0)}% {0 if i%2 else 1.4}%' for i in range(41)]+[f'{100-i*2.5}% {100 if i%2 else 98.6}%' for i in range(41)])+')').replace('PINK',pink())
JS=r'''(()=>{const d=document,H=d.documentElement,q=(s,r=d)=>r.querySelector(s),Q=(s,r=d)=>[...r.querySelectorAll(s)];H.classList.add('js');
const calme=matchMedia('(prefers-reduced-motion:reduce)').matches;
const io=new IntersectionObserver(e=>e.forEach(x=>{if(x.isIntersecting){x.target.classList.add('vu');io.unobserve(x.target)}}),{threshold:.18});Q('.dev,.fin,.tel').forEach(x=>io.observe(x));
const h=q('.hero');if(h){const T=JSON.parse(q('#tissus').textContent),s=q('.siege'),c=q('#ouv circle'),cur=q('.cur'),nxt=q('.nxt'),A=q('.aplat'),Bb=q('.aplat.b');let i=0,occ=0,touche=0,raf;
const pose=(g,id)=>{Q('ellipse,path',g).forEach((e,k)=>e.setAttribute('fill',`url(#${k==1?'s':'b'}-${id})`))};
const frappe=dl=>{if(calme)return;s.classList.remove('tape');s.getBoundingClientRect();s.style.setProperty('--dl',dl+'s');s.classList.add('tape')};
const va=(n,main)=>{if(n===i||occ)return;if(main)touche=1;occ=1;i=n;const t=T[n];Q('.nuancier button').forEach((b,k)=>b.setAttribute('aria-pressed',k===n));q('.quel').textContent=t[1];pose(nxt,t[0]);Bb.style.background=t[2];H.style.setProperty('--txt',t[3]);H.style.setProperty('--pp',t[4]);frappe(.55);
const fin=()=>{pose(cur,t[0]);c.setAttribute('r',0);A.style.background=t[2];Bb.style.clipPath='circle(0 at 70% 74%)';occ=0};if(calme)return fin();const t0=performance.now();const pas=m=>{const p=Math.min(1,(m-t0)/900),e=1-Math.pow(1-p,3);c.setAttribute('r',e*820);Bb.style.clipPath=`circle(${e*130}% at 70% 74%)`;p<1?raf=requestAnimationFrame(pas):fin()};raf=requestAnimationFrame(pas)};
Q('.nuancier button').forEach((b,k)=>b.addEventListener('click',()=>va(k,1)));s.addEventListener('click',()=>va((i+1)%T.length,1));frappe(.3);
if(!calme){let n=0;const auto=setInterval(()=>{if(touche||n>4||scrollY>200){if(touche||n>4)clearInterval(auto);return}n++;va((i+1)%T.length)},3600)}}
const nu=q('.nu');if(nu){const f=q('figure',nu),fil=q('.fil',nu),M=Q('.mots>div',nu);const maj=()=>{const r=nu.getBoundingClientRect(),p=Math.max(0,Math.min(1,-r.top/(r.height-innerHeight))),k=(a,b)=>Math.max(0,Math.min(1,(p-a)/(b-a))),a=k(.16,.42),b=k(.58,.84);f.style.setProperty('--a',a);f.style.setProperty('--b',b);const x=b>0?b:a;fil.style.left=(100-x*100)+'%';fil.style.opacity=(x>0&&x<1)?1:0;const n=b>.5?2:a>.5?1:0;M.forEach((m,j)=>m.classList.toggle('on',j===n))};addEventListener('scroll',maj,{passive:true});addEventListener('resize',maj);maj()}
const fin=q('.fin');if(fin)Q('.gans button').forEach(b=>{const m=()=>{fin.style.setProperty('--ffond',b.dataset.c);fin.style.setProperty('--ftxt',b.dataset.t)};b.addEventListener('click',m);b.addEventListener('pointerenter',e=>e.pointerType=='mouse'&&m())});
const F=q('.dem form');if(F){const p=q('.mot p'),S=q('.sms'),L=q('.mel');const maj=()=>{const v=n=>Q(`[name=${n}]:checked`,F).map(x=>x.value.toLowerCase()),o=v('o'),e=v('e'),vi=F.ville.value.trim();const liste=a=>a.length<2?a.join(''):a.slice(0,-1).join(', ')+' et '+a.at(-1);
const m='Bonjour Charlotte,\n\nJ’aimerais vous confier : '+(o.length?liste(o)+'.':'…')+(e.length?'\nCe qui ne va plus : '+liste(e)+'.':'')+(vi?'\nJe suis à '+vi+'.':'')+'\n\nJe joins des photos. Pouvez-vous me donner une fourchette de prix ?\n\nMerci !';p.textContent=m;S.href='sms:TEL?&body='.replace('TEL',S.dataset.t)+encodeURIComponent(m);L.href='mailto:'+L.dataset.m+'?subject='+encodeURIComponent('Demande de prix'+(o.length?' : '+liste(o):''))+'&body='+encodeURIComponent(m)};F.addEventListener('input',maj);F.addEventListener('submit',e=>e.preventDefault());maj()}
})()'''
FAV="data:image/svg+xml,"+__import__('urllib.parse',fromlist=['q']).quote('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><path fill="#e8852c" d="M0 0h32v32H0z"/><ellipse cx="16" cy="12" rx="6" ry="8" fill="#17120f"/><path d="M6 22q10 4 20 0v4q-10 3-20 0z" fill="#17120f"/></svg>')
BIZ={"@type":["LocalBusiness","HomeAndConstructionBusiness"],"@id":B+"/#atelier","name":"L’Atelier de Charlotte","description":"Artisan tapissier à Joinville-le-Pont : réfection de fauteuils, chaises et canapés, housses, coussins, rideaux et têtes de lit sur mesure.","url":B+"/","telephone":T4,"email":ML,"image":B+"/i/orange.webp","priceRange":"100 à 2 000 €","founder":{"@type":"Person","name":"Charlotte Lamey","jobTitle":"Artisan tapissier décorateur"},"address":{"@type":"PostalAddress","streetAddress":"12 bis avenue Racine","postalCode":"94340","addressLocality":"Joinville-le-Pont","addressRegion":"Île-de-France","addressCountry":"FR"},"geo":{"@type":"GeoCoordinates","latitude":48.8254591,"longitude":2.4752846},"areaServed":["Joinville-le-Pont","Saint-Maur-des-Fossés","Nogent-sur-Marne","Champigny-sur-Marne","Le Perreux-sur-Marne","Saint-Maurice","Charenton-le-Pont","Vincennes","Paris","Île-de-France"],"sameAs":[G,IG,"https://www.facebook.com/latelierdecharlottejoinville/","https://www.houzz.fr/pro/latelierdecharlottejoinvillelepont"],"hasOfferCatalog":{"@type":"OfferCatalog","name":"Services","itemListElement":[{"@type":"Offer","itemOffered":{"@type":"Service","name":n}} for n in("Réfection de fauteuil","Réfection de chaises","Réfection et housse de canapé","Coussins sur mesure","Rideaux sur mesure","Tête de lit","Conseil et recherche de tissus")]}}
def faqld(F): return {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":a,"acceptedAnswer":{"@type":"Answer","text":b}} for a,b in F]}
def page(path,title,desc,body,ld,cls=''):
    u=B+path;assert len(title)<=62,(len(title),title);assert len(desc)<=158,(len(desc),desc)
    g=[{"@type":"WebSite","@id":B+"/#site","url":B+"/","name":"L’Atelier de Charlotte","inLanguage":"fr-FR"},{"@type":"WebPage","@id":u,"url":u,"name":title,"description":desc,"isPartOf":{"@id":B+"/#site"},"about":{"@id":B+"/#atelier"},"inLanguage":"fr-FR"},BIZ]+ld
    h=f'''<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title><meta name="description" content="{desc}"><meta name="robots" content="noindex,nofollow"><link rel="canonical" href="{u}"><meta property="og:type" content="website"><meta property="og:locale" content="fr_FR"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{u}"><meta property="og:image" content="{B}/i/partage.jpg"><meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#e8852c"><link rel="icon" href="{FAV}"><link rel="preload" href="/f/pochoir.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="/s.css"><script type="application/ld+json">{json.dumps({"@context":"https://schema.org","@graph":g},ensure_ascii=False,separators=(',',':'))}</script></head><body class="{cls}"><a class="saut" href="#c">Aller au contenu</a>
<header class="haut">{'<span></span>' if path=='/' else '<a class="nom" href="/">L’Atelier de Charlotte</a>'}<nav aria-label="Menu"><a href="/#realisations">Réalisations</a><a href="/#prix">Prix</a><a href="/refection-fauteuil-voltaire/">Fauteuil Voltaire</a><a href="/renovation-canape/">Canapé</a><a class="t" href="tel:{T4}">{TEL}</a></nav></header>
<main id="c">{body}</main>
<footer class="pied"><span>L’Atelier de Charlotte, Charlotte Lamey, artisan tapissier</span><a href="/refection-fauteuil-voltaire/">Réfection de fauteuil Voltaire</a><a href="/renovation-canape/">Rénovation de canapé</a><a href="{IG}">Instagram</a><span>Maquette de présentation par Atelier NA, site non officiel</span></footer>
<div class="barre"><a href="tel:{T4}">Appeler</a><a href="{'' if path=='/' else '/'}#demande">Montrer mon siège</a></div>
<script src="/s.js" defer></script></body></html>'''
    import re;a,b=h.split('<body',1);b=re.sub(r' ([?!:;»€])','\u00a0\\1',b);b=b.replace('« ','«\u00a0').replace('Napoléon III','Napoléon\u00a0III');h=a+'<body'+b
    os.makedirs(R+path.strip('/'),exist_ok=True);open(R+path.strip('/')+('/' if path!='/' else '')+'index.html','w').write(h)
def im(n,alt,w,h,lazy=True): return f'<img src="/i/{n}.webp" alt="{alt}" width="{w}" height="{h}"{" loading=lazy" if lazy else ""} decoding="async">'
def fig(cl,n,w,h,b,t,alt): return f'<figure class="{cl}"><div class="dev">{im(n,alt,w,h)}</div><figcaption><b>{b}</b>{t}</figcaption></figure>'
C=['#e8852c','#d92a63','#e4402f','#e0b12c','#8fb3cf']
def cartes(s): 
    r=[-2,1.5,-1,2.4,-1.6,1,-2.2,1.8,-1,2]
    return ''.join(f'<span style="--c:{C[(i*3+i//2)%5]};--r:{r[i]}deg;--k:{i}">{x}</span>' for i,x in enumerate(s))
def contact(): return f'''<section class="num" id="contact"><h2>Appelez Charlotte</h2><a class="tel" href="tel:{T4}" aria-label="Appeler le {TEL}">{cartes(TEL.replace(' ',''))}</a>
<div class="adr"><p><b>L’atelier</b>12 bis avenue Racine<br>94340 Joinville-le-Pont<br><a href="{G}">Ouvrir l’itinéraire</a></p><p><b>Sur rendez-vous</b>Par téléphone ou par mail<br><a href="mailto:{ML}">{ML}</a></p><p><b>Déplacements</b>Paris et toute l’Île-de-France, dont Saint-Maur, Nogent, Champigny, Le Perreux, Saint-Maurice et Charenton</p></div></section>'''
def faq(F,t='Avant de vous lancer'): return f'<section class="faq"><h2>{t}</h2><div>'+''.join(f'<details{" open" if i==0 else ""}><summary>{a}</summary><p>{b}</p></details>' for i,(a,b) in enumerate(F))+'</div></section>'
GANS=[('Bergamote','#e8622a'),('Corail','#ee5a4c'),('Cerise','#a5162e'),('Fuchsia','#cf2378'),('Quetsche','#77616e'),('Anis','#a9b95c'),('Fougère','#7d9a4a'),('Reinette','#3d6236')]
F1=[("Combien coûte la réfection d’un fauteuil ?","Le prix dépend de l’état du siège, de sa taille et du tissu. Charlotte annonce des devis de 100 à 2 000 € en moyenne. Avec quelques photos, elle peut donner une fourchette avant le rendez-vous."),
("Faut-il apporter le fauteuil à l’atelier ?","L’atelier est au 12 bis avenue Racine, à Joinville-le-Pont, et reçoit sur rendez-vous. Charlotte se déplace aussi à Paris et en Île-de-France. Des clients racontent qu’elle est venue chercher leur fauteuil et qu’elle l’a livré : demandez-lui pour le vôtre."),
("Charlotte aide-t-elle à choisir le tissu ?","Oui, le conseil et la recherche de tissus font partie de son travail. Elle peut présenter des échantillons, à essayer directement sur le siège."),
("Quels meubles peut-elle rénover ?","Fauteuils Voltaire, cabriolets, bergères, crapauds, chaises, tabourets, canapés anciens ou contemporains. Elle confectionne aussi des coussins, des housses, des rideaux et des têtes de lit sur mesure."),
("Le bois est-il repris aussi ?","Oui, quand c’est utile. Sur ses réalisations, le bois a été poncé puis verni ou peint avant la pose du tissu."),
("Dans quelles villes travaille-t-elle ?","À Joinville-le-Pont et autour : Saint-Maur-des-Fossés, Nogent-sur-Marne, Champigny-sur-Marne, Le Perreux-sur-Marne, Saint-Maurice, Charenton-le-Pont, Paris et le reste de l’Île-de-France.")]
sw=''.join(f'<li><button type="button" aria-pressed="{"true" if k==0 else "false"}" aria-label="Choisir : {t[1]}" style="background-image:url(/i/t-{t[0]}.webp)"></button></li>' for k,t in enumerate(T))
AV=[("Elle a su trouver le bon tissu. La réalisation est parfaite.","Christine F., 2023",1),("Nos tabourets de bar tombaient en lambeaux […]. Son travail, en plus d’être rapide, est beau et infiniment soigné.","Anne-Sophie B., 2024",0),("J’ai fait recouvrir 6 galettes de chaises et vraiment je recommande l’Atelier de Charlotte.","Isabelle B., novembre 2026",0),("Ce ne sont plus juste des meubles, mais une jolie rencontre.","Mag, 2023",0),("Il a rencontré sa créatrice et est revenu de l’au-delà plus beau et confortable que jamais.","Thierry B., à propos de son fauteuil fétiche, 2022",0),("1er RV excellent, grande écoute, travail soigné et rapide ; et livraison de notre fauteuil rénové en plus !","Catherine D., février 2026",0),("Nous avons apprécié la grande diversité des tissus avec un plus : des échantillons à domicile […].","Janine G., 2022",0)]
AV[0]=("La réfection est parfaitement réalisée, dans le délai annoncé.","Raphaëlle M., fauteuil Voltaire, 2025",0)
P=lambda n,l,t='checkbox':''.join(f'<label><input type="{t}" name="{n}" value="{x}"><span>{x}</span></label>' for x in l)
home=f'''<section class="hero" aria-label="Accueil"><div class="aplat"></div><div class="aplat b"></div><div class="in">
<h1><span class="a">L’Atelier</span><span class="a">de</span><span>Charlotte</span><small>Tapissier à Joinville-le-Pont</small></h1>
<div class="bas"><a class="btn" href="#demande">Montrer mon siège</a><p>Fauteuils, chaises et canapés remis en état, dans le tissu que vous choisissez.</p></div>
<div class="piece">{chair()}<div class="choix"><ul class="nuancier" aria-label="Changer le tissu du fauteuil">{sw}</ul><p class="quel" aria-live="polite">{T[0][1]}</p></div></div></div>
<script type="application/json" id="tissus">{json.dumps([t[:5] for t in T],ensure_ascii=False)}</script></section>
<section class="nu"><div class="col"><div><h2>Un canapé Ploum, de Ligne Roset, rhabillé en 2025</h2><div class="mots"><div class="on"><h3>Avant</h3><p>Le tissu a vieilli, il se détend et il plisse. La forme, elle, n’a pas bougé.</p></div><div><h3>À nu</h3><p>La housse part. La mousse apparaît, avec tous ses points de capiton.</p></div><div><h3>Rhabillé</h3><p>Nouvelle housse, retendue à chaque creux. Projet à moins de 1 000 €.</p></div></div></div>
<figure>{im('ploum1','Canapé Ploum gris au tissu détendu, avant rénovation',988,740)}{im('ploum2','Le même canapé sans housse, mousse apparente',988,740)}{im('ploum3','Le canapé Ploum rhabillé d’un tissu gris mauve',988,740)}<i class="fil"></i></figure></div></section>
<section class="sortis" id="realisations"><h2>Sortis de l’atelier</h2><div class="mur">
{fig('e1','orange',988,740,'Canapé deux places','Côtelé rouille, coussins bleu pétrole à volants plats.','Canapé regarni d’un tissu côtelé rouille avec quatre coussins bleu pétrole')}
{fig('e2','nap',716,1079,'Chaise Napoléon III','Assise refaite en crin, bois poncé et verni, tissu Casal terre cuite, clous.','Chaise Napoléon III en bois verni, assise à motif terre cuite cloutée')}
{fig('e3','directoire',266,352,'Fauteuil Directoire','Deux tissus coordonnés de la collection Vega.','Fauteuil Directoire garni de jaune, dossier à motif géométrique')}
{fig('e4','medaillons',536,355,'Paire de médaillons','Le même motif en deux couleurs, une assise rouge, une assise prune.','Deux fauteuils médaillon blancs aux dossiers à motif ikat, assises rouge et prune')}
{fig('e5','bergere',352,355,'Fauteuil gondole','Toile jungle, extérieur vert, clous rapprochés.','Fauteuil gondole garni d’une toile à motif jungle')}
{fig('e7','priedieu',356,1079,'Prie-dieu','Peint en noir mat, tissu Casal, double passepoil noir.','Prie-dieu peint en noir avec assise en tissu noir et blanc')}
{fig('e6','gris',988,740,'Canapé à dossier gondole','Velours gris, galon posé le long du bois.','Canapé ancien à cadre de bois regarni de velours gris, photographié à l’atelier')}
{fig('e8','traineau',244,352,'Chaise des années 60','Assise bleu canard.','Chaise en bois courbé à assise bleu canard')}
{fig('e9','coussins',446,356,'Coussins sur mesure','Velours et lainage, ronds appliqués.','Deux coussins à formes géométriques orange, bleu et gris')}
{fig('e10','zafu',676,586,'Zafus','Deux coussins de méditation refaits comme l’original, en plus colorés.','Deux zafus empilés jaune, bleu et gris')}
</div></section>
<section class="fin"><div class="in"><div><h2>Clous ou passepoil&nbsp;?</h2><p class="lead">La finition cache la couture entre le tissu et le bois. Ton sur ton, elle disparaît. Dans une autre couleur, elle dessine le siège.</p><ul class="gans">{''.join(f'<li style="--k:{k}"><button type="button" data-c="{c}" data-t="{"#f6f1f0" if n in("Cerise","Quetsche","Reinette") else "#17120f"}"><span>{n}</span><i style="--c:{c}"></i></button></li>' for k,(n,c) in enumerate(GANS))}</ul></div>
<div><figure>{im('clous','Clous de tapissier de plusieurs tailles et marteau, sur la table de l’atelier',1020,1079)}<figcaption>Clous argentés, noirs ou bronze, petits ou larges.</figcaption></figure><figure class="cl2">{im('clous-nap','Rang de clous bronze sur une assise à motif terre cuite',354,300)}<figcaption>Posés un à un sur la chaise Napoléon III.</figcaption></figure></div></div></section>
<section class="prix" id="prix"><p class="gros">100 à 2&nbsp;000&nbsp;€<small>la fourchette moyenne des devis de Charlotte</small></p><div><h2>L’état, la taille, le tissu</h2><p>Ce sont les trois choses qui font le prix. Des photos suffisent pour une première fourchette.</p><dl><div><dt>Housse de canapé Ploum, 2025</dt><dd>moins de 1 000 €</dd></div><div><dt>Canapé regarni, 2024</dt><dd>1 000 à 3 000 €</dd></div></dl></div></section>
<section class="avis"><div class="in"><div class="tete"><div aria-hidden="true"><span class="carte" style="--c:#d92a63;--r:-3deg">5</span> <span class="carte" style="--c:#e8852c;--r:2deg">5</span></div><h2>55 avis Google, tous à cinq étoiles</h2></div><div class="dits">{''.join(f'<blockquote><p>« {a} »</p><footer>{b}</footer></blockquote>' for a,b,_ in AV)}</div><p><a href="{G}">Lire tous les avis sur Google</a>, relevés le 26 décembre 2026</p></div></section>
<section class="dem" id="demande"><div class="in"><h2>Montrez votre siège</h2><form><fieldset><legend>Qu’est-ce que c’est&nbsp;?</legend><div class="puces">{P('o',['Un fauteuil','Des chaises','Un canapé','Des coussins','Des rideaux','Une tête de lit'])}</div></fieldset><fieldset><legend>Qu’est-ce qui ne va plus&nbsp;?</legend><div class="puces">{P('e',['Le tissu est usé','L’assise s’affaisse','Le bois est abîmé','La couleur me lasse'])}</div></fieldset><label class="l" for="ville">Votre ville</label><input type="text" id="ville" name="ville" autocomplete="address-level2"></form>
<div class="mot"><p aria-live="polite">Bonjour Charlotte,</p><div class="envoi"><a class="btn sms" data-t="{T4}" href="sms:{T4}">Envoyer par SMS</a><a class="btn c mel" data-m="{ML}" href="mailto:{ML}">Envoyer par mail</a></div><small>Le message s’ouvre dans votre téléphone. Ajoutez une photo de face et une de l’assise, puis envoyez.</small></div></div></section>
{faq(F1)}{contact()}'''
page('/','Tapissier à Joinville-le-Pont (94) : L’Atelier de Charlotte','Fauteuils, chaises et canapés remis en état à Joinville-le-Pont : conseil tissus, clous, passepoil. 55 avis à 5 étoiles. Prix sur photos au 06 64 36 06 54.',home,[faqld(F1)])
def et(L): return '<ol class="etapes">'+''.join(f'<li style="--c:{C[i]};--r:{[-2,1.5,-1,2][i]}deg"><b>{a}</b>{b}</li>' for i,(a,b) in enumerate(L))+'</ol>'
def bc(n,p): return {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Accueil","item":B+"/"},{"@type":"ListItem","position":2,"name":n,"item":B+p}]}
def svc(n,d): return {"@type":"Service","name":n,"description":d,"provider":{"@id":B+"/#atelier"},"areaServed":"Île-de-France"}
def ph(t,p,c): return f'<section class="ph" style="--fond:{c}"><div class="in"><h1>{t}</h1><div class="c"><p>{p}</p><a class="btn" href="/#demande">Montrer mon siège</a></div></div></section>'
FV=[("Quel est le prix d’une réfection de fauteuil Voltaire ?","Il dépend de l’état du garnissage et des ressorts, de la reprise du bois et du tissu choisi. Les devis de Charlotte vont de 100 à 2 000 € en moyenne, tous sièges confondus. Envoyez des photos pour une fourchette sur le vôtre."),("Peut-on moderniser un Voltaire ?","Oui. Un tissu graphique, un bois peint ou un double passepoil de couleur suffisent à changer son allure. Plusieurs clients sont venus pour cela."),("Combien de temps faut-il ?","Charlotte annonce un délai avec le devis. Ses clients soulignent dans leurs avis qu’elle le respecte."),("Où déposer mon fauteuil ?","À l’atelier, 12 bis avenue Racine à Joinville-le-Pont, sur rendez-vous. Charlotte se déplace aussi à Paris et en Île-de-France.")]
volt=ph('Votre Voltaire mérite un beau tissu','Charlotte Lamey remet en état les fauteuils Voltaire dans son atelier de Joinville-le-Pont : assise, bois et tissu.','#8fb3cf')+f'''<section class="txt"><div class="g"><h2>Ce qu’il faut regarder d’abord</h2><p>Un Voltaire se reconnaît à son haut dossier galbé et à ses accotoirs rembourrés. C’est un siège profond, où l’on s’assoit longtemps : l’assise fatigue en premier.</p><p>L’assise s’est-elle affaissée ? Le bois bouge-t-il, est-il marqué ? Dans quel état est le dossier ? Selon le cas, le fauteuil a besoin d’un nouveau tissu ou d’une réfection complète.</p></div><figure class="d">{im('vega17','Deux tissus vert chartreuse coordonnés et leur passepoil, avec les chiffres 1 et 7 au pochoir',1036,1079)}<figcaption>Uni et motif coordonnés de la collection Vega, avec leur double passepoil.</figcaption></figure>
<div class="w"><h2>Comment ça se passe</h2>{et([('Des photos','Vous envoyez le fauteuil de face, de côté, et l’assise. Charlotte répond avec une fourchette.'),('Le tissu','Elle vous présente des échantillons et vous conseille selon la pièce.'),('L’atelier','Garnissage, bois si besoin, pose du tissu, puis clous ou passepoil.'),('Le retour','Le fauteuil revient chez vous ou se récupère à Joinville, selon ce que vous convenez.')])}</div>
<figure class="g">{im('directoire','Fauteuil ancien garni d’un tissu jaune à motif géométrique',266,352).replace('<img','<img style="max-width:400px"')}<figcaption>Un fauteuil Directoire regarni par Charlotte, dossier à motif et assise unie.</figcaption></figure><div class="d"><h2>Ils ont confié leur Voltaire</h2><p>« Charlotte est très professionnelle et sympathique, elle a été de très bon conseil pour le choix du tissu […]. »<br>Raphaëlle M., 2025</p><p>« Nous sommes ravis de la réfection de nos 3 fauteuils (2 Voltaires et 1 crapaud). »<br>Virginie V., 2022</p><p>« 2 voltaires, 2 cabriolets et deux chaises. […] Charlotte a réalisé un travail incroyable. »<br>Mag, 2023</p></div></section>'''+faq(FV,'Vos questions')+contact()
page('/refection-fauteuil-voltaire/','Réfection de fauteuil Voltaire à Joinville-le-Pont (94)','Faire refaire un fauteuil Voltaire dans le Val-de-Marne : assise, bois, choix du tissu, prix sur photos. L’Atelier de Charlotte, 5/5 sur 55 avis Google.',volt,[faqld(FV),bc('Fauteuil Voltaire','/refection-fauteuil-voltaire/'),svc('Réfection de fauteuil Voltaire','Réfection de fauteuils Voltaire : garnissage, bois et tissu.')])
FC=[("Combien coûte la rénovation d’un canapé ?","Deux exemples : la nouvelle housse d’un canapé Ploum en 2025 a coûté moins de 1 000 €, un canapé regarni en 2024 entre 1 000 et 3 000 €. La taille et le tissu font la différence."),("Peut-on refaire une housse à l’identique ?","Oui. Une cliente lui a confié la housse d’un canapé convertible, à refaire à l’identique."),("Et si un seul coin est abîmé ?","Charlotte répare aussi une partie du canapé. Elle a repris un accotoir abîmé par des chiens, et les propriétaires disent n’y voir que du feu."),("Vaut-il mieux rénover ou racheter ?","Si la structure est saine et que la forme vous plaît, un nouveau tissu suffit souvent. Des photos permettent à Charlotte de vous répondre.")]
can=ph('Gardez le canapé, changez le tissu','Housses, assises et réfection complète, pour les canapés anciens comme pour ceux des éditeurs. À Joinville-le-Pont et en Île-de-France.','#e4402f')+f'''<section class="txt"><figure class="w cote">{im('orange2','Canapé en tissu côtelé rouille, détail des coutures et des coussins bleus',988,740,False).replace('<img','<img style="max-width:988px"')}<figcaption>Côtelé rouille, coutures nettes, coussins assortis en bleu pétrole.</figcaption></figure>
<div class="g"><h2>Trois façons de le reprendre</h2><p><b>Une housse neuve.</b> Pour un canapé déhoussable ou un modèle d’éditeur, coupée sur la forme d’origine.</p><p><b>De nouvelles assises.</b> Quand le dossier va bien mais que les coussins sont fatigués ou tachés.</p><p><b>Une réfection complète.</b> Pour un canapé ancien : garnissage, tissu, galon ou clous.</p></div><figure class="d">{im('vert','Canapé contemporain à piètement métal, coussins vert anis',988,740)}<figcaption>Un canapé contemporain, tout en vert anis.</figcaption></figure>
<figure class="g">{im('gris2','Détail d’un canapé ancien en velours gris, galon et coussins à motifs',988,740)}<figcaption>Velours gris, galon le long du bois et coussins à motifs.</figcaption></figure><div class="d"><h2>Ce qu’en disent les clients</h2><p>« Je recommande Charlotte les yeux fermés ! »<br>Mylène M., housse de canapé convertible, 2023</p><p>« Très soigné par une vraie professionnelle. »<br>Patrick E., salon de cinq éléments en nubuck capitonné, 2021</p><p>« Le travail a été réalisé dans les temps et le résultat est superbe. »<br>Fabienne S., canapé, fauteuil et bridge, 2025</p></div></section>'''+faq(FC,'Vos questions')+contact()
can=can.replace('« Très soigné par une vraie professionnelle. »','« Travail très soigné par une vraie professionnelle, agréable de surcroît. »')
page('/renovation-canape/','Rénovation et housse de canapé à Joinville-le-Pont (94)','Changer le tissu d’un canapé, refaire une housse ou les assises : exemples et prix réels. L’Atelier de Charlotte à Joinville-le-Pont, 06 64 36 06 54.',can,[faqld(FC),bc('Canapé','/renovation-canape/'),svc('Rénovation de canapé','Housse, assises et réfection complète de canapés.')])
open(R+'s.css','w').write(CSS);open(R+'s.js','w').write(JS)
open(R+'robots.txt','w').write(f'User-agent: *\nAllow: /\nSitemap: {B}/sitemap.xml\n')
open(R+'sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{B}{p}</loc><lastmod>2026-12-26</lastmod></url>' for p in('/','/refection-fauteuil-voltaire/','/renovation-canape/'))+'</urlset>')
open(R+'netlify.toml','w').write('[build]\n  publish = "."\n[[headers]]\n  for = "/*"\n  [headers.values]\n    X-Robots-Tag = "noindex, nofollow"\n[[headers]]\n  for = "/f/*"\n  [headers.values]\n    Cache-Control = "public, max-age=31536000, immutable"\n')
open(R+'llms.txt','w').write(f'''# L’Atelier de Charlotte
> Artisan tapissier décorateur à Joinville-le-Pont (Val-de-Marne). Charlotte Lamey remet en état fauteuils, chaises et canapés, et confectionne coussins, housses, rideaux et têtes de lit sur mesure.

- Adresse : 12 bis avenue Racine, 94340 Joinville-le-Pont, sur rendez-vous
- Téléphone : {TEL}. Mail : {ML}
- Zone : Joinville-le-Pont, Saint-Maur-des-Fossés, Nogent-sur-Marne, Champigny-sur-Marne, Le Perreux-sur-Marne, Saint-Maurice, Charenton-le-Pont, Paris, Île-de-France
- Prix : devis moyens de 100 à 2 000 €, selon l’état, la taille et le tissu. Fourchette possible sur photos.
- Avis Google : 5 sur 5, 55 avis (relevé du 26 décembre 2026)

## Pages
- [Accueil]({B}/) : réalisations, finitions, prix, questions
- [Fauteuil Voltaire]({B}/refection-fauteuil-voltaire/)
- [Canapé]({B}/renovation-canape/)

## Questions
'''+'\n'.join(f'- {a} {b}' for a,b in F1+FV+FC)+'\n')
