const puppeteer=require('puppeteer-core');
(async()=>{
 const b=await puppeteer.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox','--disable-dev-shm-usage','--disable-gpu'],headless:'new'});
 for(const i of [1,2,3,4]){
  const p=await b.newPage(); await p.setViewport({width:1024,height:1024,deviceScaleFactor:1});
  await p.goto('file:///tmp/pwa/logo1/l'+i+'.svg',{waitUntil:'networkidle0'});
  await p.screenshot({path:'/tmp/pwa/logo1/l'+i+'.png',omitBackground:true});
  await p.close();
 }
 await b.close(); console.log('ok');
})();
