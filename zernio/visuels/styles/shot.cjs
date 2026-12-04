const path=require('path');const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:3500,height:1450}});
await p.goto('file://'+path.resolve(__dirname,'styles.html'),{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
for(const id of ['mag','plan','sw']) await p.locator('#'+id).screenshot({path:path.join(__dirname,id+'.png')});await b.close();})();
