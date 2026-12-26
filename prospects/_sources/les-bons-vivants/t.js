const{chromium}=require('playwright');(async()=>{const b=await chromium.launch();
for(const u of['/','/bar-a-vins-saint-maur/','/privatisation-restaurant-saint-maur/'])for(const w of[390,768,1100,1440,1920]){const p=await b.newPage({viewport:{width:w,height:w<800?844:900}});p.on('pageerror',e=>console.log('ERR',e.message));p.on('response',r=>r.status()>399&&console.log(r.status(),r.url()));
await p.goto('http://localhost:8124'+u);await p.waitForTimeout(400);
const o=await p.evaluate(async()=>{const l=[...document.querySelectorAll('a[href^="/"],a[href^="#"]')].map(a=>a.href);const bad=[];for(const x of new Set(l)){const r=await fetch(x);if(!r.ok)bad.push(x);else if(x.includes('#')){const d=new DOMParser().parseFromString(await r.text(),'text/html');if(!d.getElementById(x.split('#')[1]))bad.push(x)}}
const j=JSON.parse(document.querySelector('[type="application/ld+json"]').textContent);return[document.documentElement.scrollWidth,document.querySelectorAll('h1').length,j['@graph'].map(x=>[].concat(x['@type'])[0]).join(),bad.join()]});
if(w==390||o[0]!=w)console.log(u,w,...o);
if(u!='/'&&[390,1440,768].includes(w)){await p.waitForTimeout(1500);await p.screenshot({path:`o/z${w}${u.slice(1,4)}.jpg`,type:'jpeg'})}
if(u=='/'&&w==1440){await p.evaluate(()=>{scrollTo({top:7000,behavior:'instant'})});await p.waitForTimeout(500);await p.mouse.wheel(0,-300);await p.waitForTimeout(1500);await p.screenshot({path:'o/zbarre.jpg',type:'jpeg'});
await p.evaluate(()=>document.querySelector('details').scrollIntoView({block:'center',behavior:'instant'}));await p.click('details summary');await p.waitForTimeout(900);await p.screenshot({path:'o/zfaq.jpg',type:'jpeg'})}
await p.close()}
const q=await b.newContext({reducedMotion:'reduce',viewport:{width:1440,height:900}});const p=await q.newPage();await p.goto('http://localhost:8124/');await p.waitForTimeout(300);await p.screenshot({path:'o/zreduit.jpg',type:'jpeg'});await b.close()})()
