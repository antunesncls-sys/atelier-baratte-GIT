// horaires du jour, à l'heure de Paris
const p=new Intl.DateTimeFormat('en-GB',{timeZone:'Europe/Paris',weekday:'short',hour:'2-digit',minute:'2-digit',hour12:false}).formatToParts(new Date());
const v=t=>p.find(x=>x.type===t).value,j=['Sun','Mon','Tue','Wed','Thu','Fri','Sat'].indexOf(v('weekday')),m=+v('hour')*60+ +v('minute');
const o=d=>d===1?null:(d===0||d===6)?570:510,h=n=>`${Math.floor(n/60)} h ${n%60||''}`.trim(),e=document.getElementById('etat');
if(o(j)&&m<o(j))e.textContent=`Ouvre aujourd’hui à ${h(o(j))}`;
else if(o(j)&&m<1140)e.textContent='Ouvert aujourd’hui jusqu’à 19 h';
else{let d=(j+1)%7,q='demain';if(!o(d)){d=2;q='mardi'}e.textContent=`Fermé, ouvre ${q} à ${h(o(d))}`}
document.querySelectorAll('.h tr').forEach(r=>r.dataset.j.split(',').includes(''+j)&&r.classList.add('auj'));

// les bûches : la photo s'approche de celle qu'on lit
const boite=document.querySelector('.photo'),img=boite.querySelector('img'),blocs=[...document.querySelectorAll('.recits>div')];let act=blocs[0];
function cadre(){const w=boite.clientWidth,H=boite.clientHeight,s=Math.max(w/1206,H/2144)*act.dataset.z;
 const b=(c,t,T)=>Math.min(0,Math.max(t-T*s,t/2-c*s));
 img.style.transform=`translate(${b(+act.dataset.x,w,1206)}px,${b(+act.dataset.y,H,2144)}px) scale(${s})`}
function lire(){const petit=innerWidth<=820,y=petit?innerHeight*.78:innerHeight*.5;
 const n=blocs.find(b=>{const r=b.getBoundingClientRect();return r.top<=y&&r.bottom>y})||(blocs[0].getBoundingClientRect().top>y?blocs[0]:blocs.at(-1));
 if(n!==act){act.classList.remove('vu');act=n;n.classList.add('vu');cadre()}}
cadre();addEventListener('resize',cadre);addEventListener('scroll',lire,{passive:true});lire();

// commande : une phrase qui devient un SMS
const f=document.getElementById('f'),jour=new Date(Date.now()+7*864e5).toISOString().slice(0,10);f.d.min=new Date().toISOString().slice(0,10);f.d.value=jour;
f.addEventListener('submit',x=>{x.preventDefault();const d=new Date(f.d.value+'T12:00').toLocaleDateString('fr-FR',{weekday:'long',day:'numeric',month:'long'});
 location.href='sms:+33663001360?&body='+encodeURIComponent(`Bonjour, je voudrais un gâteau pour ${f.o.value}, pour ${f.n.value} personnes, le ${d}. ${f.i.value}`.trim())});
