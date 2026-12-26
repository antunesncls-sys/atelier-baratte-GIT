const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const calme=matchMedia('(prefers-reduced-motion:reduce)').matches;

// horaires du jour, à l'heure de Paris
{const p=new Intl.DateTimeFormat('en-GB',{timeZone:'Europe/Paris',weekday:'short',hour:'2-digit',minute:'2-digit',hour12:false}).formatToParts(new Date());
const v=t=>p.find(x=>x.type===t).value,j=['Sun','Mon','Tue','Wed','Thu','Fri','Sat'].indexOf(v('weekday')),m=+v('hour')*60+ +v('minute');
const o=d=>d===1?null:(d===0||d===6)?570:510,h=n=>`${Math.floor(n/60)} h ${n%60||''}`.trim();let t;
if(o(j)&&m<o(j))t=`Ouvre aujourd’hui à ${h(o(j))}`;
else if(o(j)&&m<1140)t='Ouvert aujourd’hui jusqu’à 19 h';
else{let d=(j+1)%7,q='demain';if(!o(d)){d=2;q='mardi'}t=`Fermé, ouvre ${q} à ${h(o(d))}`}
$$('#etat,.etat').forEach(e=>e.textContent=t);
$$('.h tr').forEach(r=>r.dataset.j.split(',').includes(''+j)&&r.classList.add('auj'))}

// les photos se découvrent en entrant à l'écran
const vue=new IntersectionObserver(l=>l.forEach(e=>{if(e.isIntersecting){e.target.classList.add('la');vue.unobserve(e.target)}}),{threshold:.12});
$$('.rv').forEach(e=>vue.observe(e));

// la phrase d'accueil, mot par mot
const g=$('.g');if(g)g.innerHTML=g.textContent.trim().split(' ').map(m=>`<span>${m}</span>`).join(' ');
const mots=$$('.g span');
$$('.recits ul').forEach(u=>[...u.children].forEach((l,i)=>l.style.setProperty('--i',i)));

// les bûches : la photo s'approche de celle qu'on lit
const boite=$('.photo'),blocs=$$('.recits>div');let act=blocs[0];
function cadre(){if(!boite)return;const w=boite.clientWidth,H=boite.clientHeight,s=Math.max(w/1206,H/2144)*act.dataset.z,b=(c,t,T)=>Math.min(0,Math.max(t-T*s,t/2-c*s));
 $('img',boite).style.transform=`translate(${b(+act.dataset.x,w,1206)}px,${b(+act.dataset.y,H,2144)}px) scale(${s})`}

const une=$('.une'),pic=$('.une picture'),fen=$('.fen'),bande=$('.fen img'),barre=$('.barre'),pouce=$('.pouce');let avant=scrollY,prevu=false;
function lire(){prevu=false;const y=scrollY,H=innerHeight,petit=innerWidth<=820;
 // l'ouverture descend moins vite que la page
 if(une&&!calme&&y<une.offsetHeight)pic.style.transform=`translateY(${y*.16}px)`;
 if(g){const r=g.getBoundingClientRect(),n=Math.round((H*.88-r.top)/(H*.42)*mots.length);mots.forEach((m,i)=>m.classList.toggle('lu',i<n))}
 if(boite){const l=petit?H*.78:H*.5,n=blocs.find(b=>{const r=b.getBoundingClientRect();return r.top<=l&&r.bottom>l})||(blocs[0].getBoundingClientRect().top>l?blocs[0]:blocs.at(-1));
  if(n!==act){act.classList.remove('vu');act=n;n.classList.add('vu');cadre()}}
 // le plateau de tartelettes défile dans sa fenêtre
 if(fen){const r=fen.getBoundingClientRect(),k=Math.min(1,Math.max(0,(H-r.top)/(H+r.height)));bande.style.transform=`translateY(${-(bande.offsetHeight-r.height)*(calme?.7:.25+k*.75)}px)`}
 const seuil=une?une.offsetHeight*.8:H*.6,fin=y+H>document.documentElement.scrollHeight-160;
 if(Math.abs(y-avant)>6){barre.classList.toggle('la',y>seuil&&y<avant);avant=y}
 pouce.classList.toggle('la',y>seuil&&!fin&&!($('#f')&&$('#f').getBoundingClientRect().top<H*.7&&$('#f').getBoundingClientRect().bottom>H*.3))}
const demande=()=>{if(!prevu){prevu=true;requestAnimationFrame(lire)}};
addEventListener('scroll',demande,{passive:true});addEventListener('resize',()=>{cadre();demande()});addEventListener('load',demande);cadre();lire();

// commande : une phrase qui devient un SMS
const f=$('#f');if(f){const d=n=>new Date(Date.now()+n*864e5).toISOString().slice(0,10);f.d.min=d(0);f.d.value=d(14);
f.addEventListener('submit',x=>{x.preventDefault();const j=new Date(f.d.value+'T12:00').toLocaleDateString('fr-FR',{weekday:'long',day:'numeric',month:'long'});
 location.href='sms:+33663001360?&body='+encodeURIComponent(`Bonjour, je voudrais un gâteau pour ${f.o.value}, pour ${f.n.value} personnes, le ${j}. ${f.i.value}`.trim())})}
