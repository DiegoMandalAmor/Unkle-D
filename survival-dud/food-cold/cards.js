// Draws note cards, date labels and draft placeholders. Usage: node cards.js plan.json outdir
const {chromium}=require('playwright');const fs=require('fs'),path=require('path');
const plan=JSON.parse(fs.readFileSync(process.argv[2])),out=process.argv[3],H=__dirname;
const font=(n,f)=>`@font-face{font-family:${n};src:url(data:font/ttf;base64,${fs.readFileSync(path.join(H,'fonts',f)).toString('base64')})}`;
const css=font('Hand','architects-daughter-latin-400-normal.ttf')+font('Type','courier-prime-latin-700-normal.ttf')+font('BB','barlow-latin-700-normal.ttf')+font('BM','barlow-latin-500-normal.ttf')+`
*{box-sizing:border-box}body{margin:0;width:1920px;height:1080px;position:relative;overflow:hidden}.bg{position:absolute;inset:0;background:#929194}
.p{position:absolute;border:3px solid #1c1a1b;color:#2E2E30;font-family:Hand;white-space:nowrap}.p div{transform-origin:left}
.receipt{left:629px;top:64px;width:662px;height:950px;background:#FDFDFD;padding:132px 0 0 72px;font-size:74px;line-height:101px}.receipt:before{content:'';position:absolute;left:0;right:0;top:0;height:32px;background:#6b696c;border-bottom:3px solid #1c1a1b}.receipt b{display:block;font:700 46px/62px Type;margin-bottom:8px;white-space:normal}
.note{left:595px;top:178px;width:727px;height:725px;background:#F0EBE6;padding:84px 0 0 76px;font-size:86px;line-height:128px;box-shadow:0 12px 10px #0003;transform:rotate(-.6deg)}
.window{left:610px;top:150px;width:700px;height:780px;background:#F4EFEC;text-align:center;box-shadow:0 12px 10px #0003;font-size:118px;line-height:158px;padding-top:50px}.window b{display:block;font:700 128px/150px Type;border-bottom:4px solid #2E2E30;margin:0 70px 26px}
.nb{left:206px;top:58px;width:1508px;height:966px;background:#7f8a63;border-radius:34px}.pg{position:absolute;top:16px;bottom:22px;width:736px;background:linear-gradient(90deg,#F5F0EB 90%,#ddd3cb);border:3px solid #1c1a1b;border-radius:30px 8px 8px 30px;left:18px;padding:112px 0 0 84px;font-size:100px;line-height:156px}.pg.r{left:754px;border-radius:8px 30px 30px 8px;background:linear-gradient(270deg,#F5F0EB 90%,#ddd3cb)}
.pen{position:absolute;left:1046px;top:108px}
.lab{position:absolute;left:56px;top:56px;height:148px;min-width:330px;background:rgba(14,17,25,.59);border-radius:12px;padding:0 54px 0 39px;color:#fff;font:60px/60px BB;letter-spacing:4px;white-space:nowrap;display:inline-block}.lab:before{content:'';position:absolute;left:2px;top:18px;width:4px;height:113px;background:#DB643D}.lab div{margin-top:9px}.lab small{display:block;font:34px/36px BM;letter-spacing:2px;color:#CED9E2;margin-top:6px}
.ph{position:absolute;inset:0;font-family:BM;color:#22252b}.ph .n{position:absolute;right:56px;top:48px;font:700 64px BB;opacity:.55}.ph .t{position:absolute;left:110px;right:110px;bottom:84px;font-size:38px;line-height:50px;background:#ffffffc9;border-radius:14px;padding:26px 34px}.ph .d{position:absolute;left:50%;top:40px;width:1300px;margin-left:-650px}`;
const esc=s=>s.replace(/&/g,'&amp;').replace(/</g,'&lt;');
const pencil=`<svg class="pen" width="44" height="850" viewBox="0 0 44 850" stroke="#1c1a1b" stroke-width="3"><path d="M3 20q0-17 19-17t19 17v28H3z" fill="#e08f88"/><path d="M3 48h38v46H3z" fill="#b9b9bb"/><path d="M3 94h38v660H3z" fill="#eec04a"/><path d="M15 94v660M29 94v660" stroke="#c4952c"/><path d="M3 754h38L22 846z" fill="#efcfa4"/><path d="M15 812h14l-7 34z" fill="#333"/></svg>`;
const card=x=>{const L=x.lines.map(l=>`<div>${esc(l)}</div>`).join(''),h=x.head?`<b>${esc(x.head)}</b>`:'';
 return '<div class="bg"></div>'+(x.card=='notebook'?`<div class="p nb"><div class="pg">${L}</div><div class="pg r"></div></div>${pencil.replace('1046','938')}`:`<div class="p ${x.card}">${h}${L}</div>`)};
const bg={1:'#d9b98a',2:'#b98f6a',3:'#5b6c98',4:'#FDF6EC',5:'#a98a70',6:'#cfd3df'};
const dud=n=>fs.readFileSync(path.join(H,'../character',`${n}.svg`),'utf8').replace(/<rect width="1920"[^>]*>/g,'').replace('<svg ','<svg viewBox="420 0 1080 1080" class="d" style="height:760px" ');
const D=dud('dud_reference');
const ph=x=>`<div class="ph" style="background:${bg[x.sty]}">${x.refs.includes('DUD')?D:''}<div class="n">${x.id}</div><div class="t">${esc(x.scene||x.was||'Reuses '+x.same)}</div></div>`;
(async()=>{fs.mkdirSync(out,{recursive:true});const b=await chromium.launch();let i=0;
await Promise.all([0,1,2].map(async()=>{const p=await b.newPage({viewport:{width:1920,height:1080}});await p.setContent(`<style>${css}</style><main></main>`);await p.evaluate(()=>document.fonts.load('20px Hand').then(()=>Promise.all(['Type','BB','BM'].map(f=>document.fonts.load('20px '+f)))));
 while(i<plan.length){const x=plan[i++];await p.evaluate(h=>document.querySelector('main').innerHTML=h,x.kind=='label'?`<div class="lab"><div>${esc(x.title)}</div><small>${esc(x.sub)}</small></div>`:x.kind=='card'?card(x):ph(x));
 const o=await p.evaluate(()=>{const e=document.querySelector('.receipt,.note,.window,.pg');return e?[e.scrollWidth-e.clientWidth,e.scrollHeight-e.clientHeight]:0});if(o&&(o[0]>0||o[1]>0))console.log('OVERFLOW',x.id,o);
 await p.screenshot({path:path.join(out,x.file),omitBackground:x.kind=='label'})}}));await b.close()})();
