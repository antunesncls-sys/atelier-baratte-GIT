const {chromium}=require('playwright');
const R='/home/claude/atelier-baratte-GIT/';
const S={'riz-djondjon':['.hero','#maison','#carte','#evenements','#infos','#contact']};const S0={
 'cdp-paris':['.hero','#maison','#adresses','#carte','#moments','#infos','#contact'],
 'onaco':['.hero','#casa','#carte','#nuits','#infos','#reserver'],
 'atelier-antoine':['.hero','#savoir-faire','#cousu-main','#histoire','#infos','#devis']};
const M={'riz-djondjon':['.hero','#carte','#evenements']};
(async()=>{const b=await chromium.launch();
for(const s in S)for(const mob of [0,1]){
 const c=await b.newContext(mob?{viewport:{width:390,height:800},deviceScaleFactor:2,isMobile:true,hasTouch:true}:{viewport:{width:1440,height:900},deviceScaleFactor:1.5});
 const p=await c.newPage();p.on('pageerror',e=>console.log(s,'ERR',e.message));
 await p.clock.install({time:new Date('2026-12-18T11:30:00Z')}); // vendredi midi, sites ouverts
 await p.clock.resume();
 await p.goto('file://'+R+s+'/index.html',{waitUntil:'load',timeout:45000}).catch(e=>console.log(s,e.message));
 await p.evaluate(()=>{document.querySelectorAll('[class*=demo]').forEach(e=>{if(e!==document.body&&e!==document.documentElement)e.style.display='none'});document.body.classList.remove('has-demo');document.documentElement.classList.remove('has-demo');document.documentElement.style.scrollBehavior='auto'});
 await p.waitForTimeout(4000);
 const h=await p.evaluate(()=>document.body.scrollHeight);
 for(let y=0;y<h;y+=500){await p.evaluate(y=>scrollTo(0,y),y);await p.waitForTimeout(150)}
 for(const q of (mob?M:S)[s]){await p.evaluate(q=>{const e=document.querySelector(q);scrollTo(0,q=='.hero'?0:e.getBoundingClientRect().top+scrollY-10)},q);await p.waitForTimeout(1500);
  await p.screenshot({path:`shots/${s}-${mob?'m':'d'}-${q.replace(/\W/g,'')}.jpg`,quality:86,type:'jpeg'});}
 await c.close()}
await b.close()})();
