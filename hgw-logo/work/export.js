// render SVG -> PNG at width, transparent
const {chromium}=require('playwright');const fs=require('fs'),path=require('path');
(async()=>{const jobs=JSON.parse(fs.readFileSync(process.argv[2]));const b=await chromium.launch();const p=await b.newPage();
for(const [src,out,w] of jobs){const svg=fs.readFileSync(src,'utf8');const vb=svg.match(/viewBox="([^"]+)"/)[1].split(/\s+/).map(Number);const h=Math.round(w*vb[3]/vb[2]);
await p.setViewportSize({width:w,height:h});await p.setContent(`<html><body style="margin:0;background:transparent">${svg.replace('<svg ',`<svg width="${w}" height="${h}" `)}</body></html>`);
fs.mkdirSync(path.dirname(out),{recursive:true});await p.screenshot({path:out,omitBackground:true,clip:{x:0,y:0,width:w,height:h}});}
await b.close()})();
