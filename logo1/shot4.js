const puppeteer=require('puppeteer-core');
(async()=>{
 const b=await puppeteer.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox','--disable-dev-shm-usage','--disable-gpu'],headless:'new'});
 const p=await b.newPage(); await p.setViewport({width:1024,height:1024,deviceScaleFactor:1});
 await p.goto('file:///tmp/pwa/logo1/g4.svg',{waitUntil:'networkidle0'});
 await p.screenshot({path:'/tmp/pwa/logo1/g4.png',omitBackground:true});
 await b.close(); console.log('ok');
})();
