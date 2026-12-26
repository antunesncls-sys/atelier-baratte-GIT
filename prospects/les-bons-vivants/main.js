(()=>{const $=(s,r=document)=>[...r.querySelectorAll(s)],calme=matchMedia('(prefers-reduced-motion:reduce)').matches;
// barre : se range en descendant, revient en remontant
const bar=$('.bar')[0],salle=$('.salle')[0];let y0=scrollY,tk=0;
const mots=[];if(!calme)$('.avis blockquote p').forEach(p=>{const t=p.textContent.split(' ');p.setAttribute('aria-label',p.textContent);p.innerHTML=t.map(m=>`<span aria-hidden="true">${m}</span>`).join(' ');mots.push([p,[...p.children]])});
const maj=()=>{tk=0;const y=scrollY,h=innerHeight;bar.classList.toggle('fd',y>h*.6);if(Math.abs(y-y0)>6){bar.classList.toggle('up',y>y0&&y>h*.5);y0=y}
if(salle&&!calme){const r=salle.getBoundingClientRect(),p=Math.min(1,Math.max(0,(-r.top/(r.height-h)-.12)/.68));salle.style.setProperty('--o',(p*p*(3-2*p)).toFixed(4))}
for(const[p,s]of mots){const r=p.getBoundingClientRect(),k=(h*.9-r.top)/(h*.42);s.forEach((m,i)=>m.classList.toggle('on',k*s.length>i))}};
addEventListener('scroll',()=>{tk||(tk=requestAnimationFrame(maj))},{passive:true});addEventListener('resize',maj);maj();
const io=new IntersectionObserver(l=>l.forEach(x=>{if(x.isIntersecting){x.target.classList.add('on');io.unobserve(x.target)}}),{threshold:.12});$('.rv,.pap').forEach(x=>io.observe(x));
// vins : le format choisi remplit le verre et trie la carte
const bs=$('.fmt button'),fmt=f=>{bs.forEach(b=>b.setAttribute('aria-pressed',b.dataset.f==f));$('.vl li').forEach(l=>{const p=l.dataset[f];l.classList.toggle('no',!p);if(p)l.querySelector('b').textContent=p})};
bs.forEach(b=>b.addEventListener('click',()=>fmt(b.dataset.f)));if(bs.length)fmt('v');
// heure de Paris : ouvert ou fermé
const n=new Date(new Date().toLocaleString('en-US',{timeZone:'Europe/Paris'})),j=n.getDay(),t=n.getHours()+n.getMinutes()/60,H={1:[[12,15]],2:[[12,15]],3:[[12,15],[19,23]],4:[[12,15],[19,23]],5:[[12,15],[19,23]],6:[[12,15],[19,24]],0:[]},J=['dimanche','lundi','mardi','mercredi','jeudi','vendredi','samedi'];
const ferie=n.getDate()==1&&n.getMonth()==0,et=$('[data-etat]')[0],auj=ferie?[]:H[j];$(`.hr [data-j="${j}"]`).forEach(r=>r.classList.add('auj'));
if(et){const c=auj.find(s=>t>=s[0]&&t<s[1]),s=auj.find(s=>t<s[0]);let a,b;if(c){a='Ouvert en ce moment';b=c[0]==12?'jusqu’à 15 h':'service du soir'}else if(s){a=s[0]==12?'Ouvert ce midi':'Ouvert ce soir';b='à partir de '+s[0]+' h'}else{let k=1;while(!H[(j+k)%7].length)k++;a='Fermé pour le moment';b='réouverture '+(k==1?'demain':J[(j+k)%7])+' à 12 h'}et.innerHTML=`<b>${a}</b><br>${b}`}
$('[data-fin]').forEach(x=>{if(Date.now()>Date.parse(x.dataset.fin)){x.parentNode.classList.add('seul');x.remove()}});
})();
