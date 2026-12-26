document.documentElement.classList.add('js');
const $=(s,r=document)=>[...r.querySelectorAll(s)];
// Menu mobile
const b=$('.burger')[0],n=$('.top nav')[0];
b.onclick=()=>b.setAttribute('aria-expanded',n.classList.toggle('open'));
n.onclick=()=>{n.classList.remove('open');b.setAttribute('aria-expanded',false)};
// Ouvert ou fermé, à l'heure de Paris
const H=JSON.parse(document.body.dataset.h||'null');
if(H){
  const p=new Date(new Date().toLocaleString('en-US',{timeZone:'Europe/Paris'})),d=p.getDay(),m=p.getHours()*60+p.getMinutes();
  const t=x=>{const[a,c]=x.split(':');return a*60+ +c},f=x=>x.replace(/^0/,'').replace(':','h').replace(/h00$/,'h');
  const J=['dimanche','lundi','mardi','mercredi','jeudi','vendredi','samedi'];
  const cur=H[d].find(([o,c])=>m>=t(o)&&m<t(c));let txt;
  if(cur)txt='Ouvert, jusqu\u2019à '+f(cur[1]);
  else for(let i=0;i<8;i++){const k=(d+i)%7,s=H[k].find(([o])=>i||t(o)>m);if(s){txt='Fermé, ouvre '+(i?i==1?'demain':J[k]:'')+' à '+f(s[0]);txt=txt.replace('  ',' ');break}}
  $('.st').forEach(e=>{e.classList.add(cur?'on':'off');e.lastElementChild.textContent=txt});
  $(`.hrs [data-d="${d}"]`).forEach(e=>e.classList.add('now'));
}
// Onglets de tarifs
$('.tabs').forEach(T=>{const B=$('button',T);B.forEach(x=>x.onclick=()=>B.forEach(y=>{const on=x==y;y.setAttribute('aria-selected',on);document.getElementById(y.getAttribute('aria-controls')).hidden=!on}))});
// Avant / après
$('.ba input').forEach(i=>i.oninput=()=>i.parentNode.style.setProperty('--x',i.value+'%'));
// Plan chargé seulement à la demande
$('[data-map]').forEach(x=>x.onclick=()=>{const i=document.createElement('iframe');i.src='https://www.google.com/maps?q='+encodeURIComponent(x.dataset.map)+'&output=embed';i.title='Plan d\u2019accès';x.replaceWith(i)});
// Formulaire de démonstration : rien n'est envoyé
$('form').forEach(f=>f.onsubmit=e=>{e.preventDefault();const o=$('.ok',f)[0];o.hidden=false;o.textContent='Merci. Ceci est une maquette : la demande n\u2019a pas été envoyée. Sur le site final, elle arrivera dans votre boîte mail.'});
// Apparition douce
const io=new IntersectionObserver(E=>E.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{rootMargin:'0px 0px -8% 0px'});
$('.rv').forEach(e=>io.observe(e));
