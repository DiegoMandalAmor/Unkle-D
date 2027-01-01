// draws every caption state as a transparent PNG: cap-<shot>-<lines shown>.png
const v=require('./video.json'),out=process.argv[2];
(async()=>{const b=await require('playwright').chromium.launch(),p=await b.newPage({viewport:{width:1920,height:1080}});
for(const [i,s] of v.shots.entries())for(let n=1;n<=s.lines.length;n++){
 const h=s.lines.map((l,k)=>`<div style="visibility:${k<n?'visible':'hidden'}">${l.replace(/\*(.+?)\*/g,'<span style="color:#ffd23f">$1</span>')}</div>`).join('');
 await p.setContent(`<body style="margin:0"><div style="position:absolute;left:0;right:0;bottom:44px;text-align:center;font:900 72px/84px Inter;color:#fff;-webkit-text-stroke:16px #1d1a22;paint-order:stroke fill;letter-spacing:-.5px">${h}</div>`);
 await p.screenshot({path:`${out}/cap-${i}-${n}.png`,omitBackground:true})}
await b.close()})();
