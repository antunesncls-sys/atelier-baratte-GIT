const {chromium}=require('playwright'),fs=require('fs');(async()=>{const b=await chromium.launch();
await Promise.all(fs.readFileSync('names.txt','utf8').trim().split('\n').map(async l=>{const[k,f]=l.split(' ');const p=await b.newPage({viewport:{width:1600,height:900}});await p.goto('file://'+__dirname+'/'+k+'.html');await p.evaluate(()=>document.fonts.ready);
console.log(k,await p.evaluate(()=>[...document.querySelectorAll('.p')].map((e,i)=>e.scrollHeight>900||e.scrollWidth>1600?i+1:0).filter(Boolean)+' fonts '+[...document.fonts].filter(f=>f.status=='loaded').length));
await p.pdf({path:'out/Proposition-site-'+f+'.pdf',width:'1600px',height:'900px',printBackground:true})}));await b.close()})()
