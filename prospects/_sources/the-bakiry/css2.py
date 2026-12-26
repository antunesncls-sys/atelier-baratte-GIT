c=open('site/style.css').read().split('/* == v2 == */')[0]
c=c.replace('.nom svg{display:block;width:100%;color:var(--peche)}','.nom .logo{color:var(--peche)}')
c=c.replace('.nom svg{position:absolute;z-index:2;left:50%;top:82px;width:min(62vw,270px);transform:translateX(-50%);color:var(--cacao)}','.nom .logo{position:absolute;z-index:2;left:50%;top:74px;width:min(62vw,270px);transform:translateX(-50%);color:var(--cacao)}')
c=c.replace('footer svg{width:min(560px,72vw);display:block;margin-bottom:clamp(50px,6vw,90px)}','footer .logo{width:min(560px,72vw);margin-bottom:clamp(40px,4vw,64px)}footer address{font-style:normal;margin-bottom:clamp(50px,6vw,90px)}')
c=c.replace('.plateau img{height:min(56vw,860px);object-position:50% 78%}','.plateau .fen{height:min(56vw,860px);overflow:hidden}.plateau img{height:auto}')
c=c.replace('.plateau img{height:108vw}','.plateau .fen{height:108vw}')
c+='''/* == v2 == */
@view-transition{navigation:auto}
.logo{position:relative;aspect-ratio:892/463}
.logo svg{position:absolute;inset:0;width:100%;height:100%;fill:currentColor;fill-rule:evenodd}
.trait{fill:none;stroke:currentColor;stroke-width:1.6;opacity:0}
.jour p+p{margin-top:22px}
.suite{margin-top:20px}
.plats .suite a,.suite a{font-weight:500}

/* le logo se dessine : le gâteau au trait, puis le nom de gauche à droite */
.js .une .trait{stroke-dasharray:1;animation:trace 1.5s .25s cubic-bezier(.6,.1,.3,1) both}
.js .une .plein{animation:parait .7s 1.45s both}
.js .une .mot-l{-webkit-mask:linear-gradient(100deg,#000 42%,transparent 58%) 100% 0/250% 100%;mask:linear-gradient(100deg,#000 42%,transparent 58%) 100% 0/250% 100%;animation:ecrit 1.9s .7s cubic-bezier(.45,.1,.25,1) both}
@keyframes trace{0%{stroke-dashoffset:1;opacity:1}85%{opacity:1}100%{stroke-dashoffset:0;opacity:0}}
@keyframes parait{from{opacity:0}}
@keyframes ecrit{from{-webkit-mask-position:100% 0;mask-position:100% 0}to{-webkit-mask-position:0 0;mask-position:0 0}}
.js .bas{animation:parait .9s 1.9s both}
.une picture{inset:-1px 0 0;will-change:transform}

/* la phrase s'allume au fil de la lecture */
.js .g span{opacity:.2;transition:opacity .5s}.js .g span.lu{opacity:1}

.buches{overflow-x:clip}
.plateau+.avis{background:var(--creme);color:var(--cacao)}
/* les couches des bûches se posent une à une */
.js .recits li{transform:translateX(26px);opacity:0;transition:transform .7s cubic-bezier(.2,.7,.2,1),opacity .5s}
.js .recits .vu li{transform:none;opacity:1;transition-delay:calc(.35s + var(--i)*.11s)}

/* les photos se découvrent */
.rv{overflow:hidden}
.js .rv img{clip-path:inset(0 0 100% 0);transform:scale(1.14);transition:clip-path 1.25s cubic-bezier(.65,0,.15,1),transform 1.9s cubic-bezier(.2,.7,.2,1)}
.js .rv.la img{clip-path:inset(0);transform:none}
.plateau img{will-change:transform}

/* questions */
:root{interpolate-size:allow-keywords}
.faq details::details-content{height:0;overflow:clip;transition:height .45s cubic-bezier(.3,.7,.2,1),content-visibility .45s allow-discrete}
.faq details[open]::details-content{height:auto}

/* barre qui revient quand on remonte */
.barre{position:fixed;z-index:8;inset:0 0 auto;display:flex;align-items:center;gap:40px;padding:12px var(--marge);background:var(--creme);transform:translateY(-101%);visibility:hidden;transition:transform .5s cubic-bezier(.3,.7,.2,1),visibility .5s}
.barre.la{transform:none;visibility:visible}
.marque{display:block;color:var(--bronze)}.barre .marque{width:128px}.marque svg{display:block;width:100%;fill:currentColor;fill-rule:evenodd}
.barre nav{display:flex;gap:32px;margin-left:auto;font-weight:500}.barre nav a,.une nav a{text-decoration:none;background:linear-gradient(currentColor,currentColor) 0 100%/0 1px no-repeat;transition:background-size .4s;padding-bottom:3px}
.barre nav a:hover,.une nav a:hover,.barre [aria-current]{background-size:100% 1px;text-decoration:none}
.barre .btn{padding:14px 24px;font-size:16px}
.pouce{display:none}

/* pages brunch et gâteaux */
.page{background:var(--creme)}
.tete{display:grid;grid-template-columns:7fr 5fr;min-height:min(100svh,900px)}
.tete .txt{padding:clamp(28px,3vw,44px) clamp(30px,6vw,110px) clamp(60px,6vw,100px) var(--marge);display:flex;flex-direction:column;align-items:flex-start}
.haut{display:flex;align-items:center;gap:clamp(24px,3.4vw,56px);margin-bottom:auto;width:100%}.haut nav{display:flex;gap:clamp(16px,2vw,30px);font-weight:500}.haut nav a{text-decoration:none;padding-bottom:3px;background:linear-gradient(currentColor,currentColor) 0 100%/0 1px no-repeat;transition:background-size .4s}.haut nav a:hover,.haut [aria-current]{background-size:100% 1px}
.tete .marque{width:150px;flex:none;color:inherit}
.tete h1{font-size:clamp(42px,5.9vw,96px);line-height:1.02;margin:64px 0 36px;max-width:11ch}
.tete p{max-width:46ch;font-size:clamp(18px,1.35vw,20px)}.tete p+p,.tete p+.btn,.tete .btn{margin-top:26px}
.tete figure{min-height:560px;position:relative}.tete figure img{position:absolute;inset:0}
.sombre{background:var(--cacao);color:var(--peche)}.sombre h1{color:var(--creme)}
.rose{background:var(--peche)}
.tete.rose{grid-template-columns:6fr 6fr}
.tete.inv{grid-template-columns:5fr 7fr}.inv figure{order:-1}.inv .txt{justify-content:center;padding:80px var(--marge) 80px clamp(30px,7vw,120px)}.inv h2{margin-bottom:.6em}
.toasts{padding:clamp(80px,9vw,150px) var(--marge)}
.toasts ol{list-style:none;padding:0;margin-top:clamp(40px,5vw,80px)}
.toasts li{display:grid;grid-template-columns:5fr 7fr;gap:12px clamp(30px,7vw,120px);align-items:baseline;border-top:1px solid #cbb7a5;padding:clamp(18px,2vw,30px) 0;transition:padding .5s cubic-bezier(.3,.7,.2,1),background .4s}
.toasts li:hover{padding-left:24px;background:var(--peche)}
.toasts h3{font-size:clamp(32px,4.2vw,66px);line-height:1.05}.toasts p{font-size:clamp(18px,1.4vw,21px);max-width:42ch}
.avis{background:var(--bronze);color:var(--creme);padding:clamp(80px,9vw,150px) var(--marge)}
.avis blockquote{font:400 clamp(27px,3.35vw,52px)/1.26 Gowun,serif;letter-spacing:-.02em;max-width:24em;text-wrap:balance}.avis cite{display:block;font:400 16px Hanken,sans-serif;letter-spacing:0;margin-top:28px}
.page .faq{background:var(--peche)}.page .cde{background:var(--creme)}

@media(max-width:820px){
 .barre{display:none}
 .une nav{gap:16px;justify-content:space-between}
 .pouce{position:fixed;z-index:8;inset:auto 0 0;display:grid;grid-template-columns:1fr 1.25fr 1fr;background:var(--creme);transform:translateY(101%);transition:transform .45s cubic-bezier(.3,.7,.2,1);padding-bottom:env(safe-area-inset-bottom)}
 .pouce.la{transform:none}.pouce a{text-align:center;padding:17px 4px;text-decoration:none;font-weight:500;font-size:16px}.pouce a:nth-child(2){background:var(--cacao);color:var(--creme)}
 footer{padding-bottom:96px}
 .tete,.tete.rose,.tete.inv{grid-template-columns:1fr;min-height:0}
 .tete .txt{padding:26px var(--marge) 56px}.haut{flex-direction:column;align-items:stretch;gap:22px;margin-bottom:46px}.haut nav{justify-content:space-between;gap:10px;font-size:16px}.tete .marque{width:140px}.tete h1{margin:0 0 26px;font-size:42px;max-width:none}
 .tete figure{min-height:0;height:118vw}.inv .txt{padding:64px var(--marge)}
 .toasts li{grid-template-columns:1fr}
}
@media(prefers-reduced-motion:reduce){.js .une .mot-l{-webkit-mask:none;mask:none}.js .g span,.js .recits li,.js .recits>div:not(.vu){opacity:1;transform:none}.js .rv img{clip-path:none;transform:none}.une .plein{opacity:1}}
@media print{.js .rv img{clip-path:none}}
'''
open('site/style.css','w').write(c)
