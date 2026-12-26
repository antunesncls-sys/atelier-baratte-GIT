// 1) captures bureau et mobile des maquettes  2) impression des PDF. Usage : node pdf.js captures|pdf [slug ...]
const {chromium}=require('playwright'),fs=require('fs'),cp=require('child_process');
const I=__dirname+'/',T=I+'.pdf/';fs.mkdirSync(T+'shots',{recursive:true});fs.mkdirSync(T+'out',{recursive:true});
const D=JSON.parse(cp.execSync(`python3 -c "import json,sys;sys.path.insert(0,'${I}');from pdf_data import D;print(json.dumps({k:[v['file'],[x[0] for x in v['sc']],[x[0] for x in v['mob']]] for k,v in D.items()}))"`));
const K=process.argv.slice(3).length?process.argv.slice(3):Object.keys(D);
(async()=>{const b=await chromium.launch();
if(process.argv[2]=='captures')for(const k of K){for(const m of[0,1]){
 const c=await b.newContext(m?{viewport:{width:390,height:800},deviceScaleFactor:2,isMobile:true,hasTouch:true,reducedMotion:'reduce'}:{viewport:{width:1440,height:900},deviceScaleFactor:1.5,reducedMotion:'reduce'});
 const p=await c.newPage();await p.clock.setFixedTime(new Date('2026-12-18T10:30:00Z'));await p.goto('file://'+I+k+'/index.html');
 await p.addStyleTag({content:'.demo-banner{display:none!important}body{padding-top:0!important}.top{top:0!important}html{scroll-behavior:auto!important;scroll-padding-top:0}'});
 await p.evaluate(()=>{document.querySelectorAll('img').forEach(i=>i.loading='eager');return document.fonts.ready});await p.waitForTimeout(400);
 for(const a of D[k][m+1]){await p.evaluate(a=>{const e=document.getElementById(a),h=document.querySelector('.top').offsetHeight,H=innerHeight;let y=e.getBoundingClientRect().top+scrollY-h;const r=H-h-e.offsetHeight;if(r>0)y-=r/2;scrollTo(0,a=='accueil'?0:y)},a);await p.waitForTimeout(200);
  await p.screenshot({path:`${T}shots/${k}-${m?'m':'d'}-${a=='accueil'&&!m?'hero':a}.jpg`,type:'jpeg',quality:84})}
 if(!m){await p.setViewportSize({width:1200,height:630});await p.evaluate(()=>scrollTo(0,0));await p.screenshot({path:`${I}moteur/img/${k}-partage.jpg`,type:'jpeg',quality:78,scale:'css'})}
 await c.close()}}
else for(const k of K){const p=await b.newPage({viewport:{width:1600,height:900}});await p.goto('file://'+T+k+'.html');await p.evaluate(()=>document.fonts.ready);
 console.log(k,'débordement :',await p.evaluate(()=>[...document.querySelectorAll('.p')].map((e,i)=>e.scrollHeight>900||e.scrollWidth>1600||[...e.querySelectorAll('.l')].some(l=>l.scrollWidth>l.clientWidth+1)?i+1:0).filter(Boolean).join(',')||'aucun'),'images manquantes :',await p.evaluate(()=>[...document.images].filter(i=>!i.naturalWidth).length));
 await p.pdf({path:`${T}out/Proposition-site-${D[k][0]}.pdf`,width:'1600px',height:'900px',printBackground:true});await p.close()}
await b.close()})()
