// node render.js <outdir> [scale] [name ...]   draws the scenes as PNGs
const path=require('path'),{svg}=require('./lib.js');const all={...require('./food-cold.js'),...require('./old-west.js'),...require('./kitchen.js')};delete all.helpers;
const [dir,scale='1',...names]=process.argv.slice(2);
(async()=>{const b=await require('playwright').chromium.launch();for(const n of names.length?names:Object.keys(all)){const p=await b.newPage({viewport:{width:1920,height:1080},deviceScaleFactor:+scale});await p.setContent('<body style="margin:0">'+svg(all[n]));await p.screenshot({path:path.join(dir,n+'.png')});await p.close()}await b.close()})();
