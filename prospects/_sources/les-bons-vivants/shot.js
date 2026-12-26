const{chromium}=require('playwright');(async()=>{const b=await chromium.launch();const only=process.argv[2];
for(const[k,u]of[['a','/'],['b','/bar-a-vins-saint-maur/'],['g','/privatisation-restaurant-saint-maur/']])for(const[n,w,h]of[['d',1440,900],['m',390,844]]){if(only&&only!=k+n)continue;const p=await b.newPage({viewport:{width:w,height:h},locale:'fr-FR'});p.on('pageerror',e=>console.log('ERR',e.message));p.on('response',r=>r.status()>399&&console.log(r.status(),r.url()));
await p.goto('http://localhost:8124'+u);
if(k=='a'){await p.waitForTimeout(1300);await p.screenshot({path:`o/i_${n}.jpg`,type:'jpeg'})}
await p.waitForTimeout(4500);const H=await p.evaluate(()=>[document.documentElement.scrollHeight,document.documentElement.scrollWidth]);console.log(k,n,H);
let i=0;for(let y=0;y<H[0];y+=h*.9){await p.mouse.wheel(0,i?h*.9:0);await p.waitForTimeout(1700);await p.screenshot({path:`o/${k}${n}${String(i++).padStart(2,'0')}.jpg`,type:'jpeg',quality:80})}
await p.close()}await b.close()})()
