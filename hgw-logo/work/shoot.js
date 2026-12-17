const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080},deviceScaleFactor:+process.argv[3]||1});
await p.goto('file:///home/user/Brand-Design-Skill/hgw-logo/kit/guidelines/hgw-logo-guidelines.html');await p.waitForTimeout(500);
const n=await p.$$eval('.slide',s=>s.length);const fs=require('fs');fs.mkdirSync(process.argv[2],{recursive:true});
const els=await p.$$('.slide');for(let i=0;i<els.length;i++){await els[i].screenshot({path:`${process.argv[2]}/slide-${String(i+1).padStart(2,'0')}.png`});}
if(process.argv[4]){await p.pdf({path:process.argv[4],width:'1920px',height:'1080px',printBackground:true});}
await b.close()})();
