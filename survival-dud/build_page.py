import json,html
from shots_cold_open import *
t=0;D=[]
for i,(n,r,s) in enumerate(S,1):
    D.append(dict(id=f'{i:03d}',n=n,t=f'{int(t//60)}:{int(t%60):02d}',d=round(len(n.split())/169*60,1),r=([f'STYLE {STY[i-1]} ({SNAME[STY[i-1]]})'] if s else [])+r.split(),p=prompt(s) if s else None)); t+=len(n.split())/169*60
Q=[dict(id=f'ref_{a}' ,n=b,r=[f'STYLE {RSTY[a]} ({SNAME[RSTY[a]]})']+(['the Dud drawing above'] if a=='DUD' else []),p=prompt(c)) for a,b,c in R]
names={a:b for a,b,c in R}
J=lambda x:json.dumps(x,ensure_ascii=False).replace('<','\\u003c')
open('page/index.html','w').write('''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Survival Dud cold open prompts</title>
<meta name="claude:search" content="Shot list of image prompts for the cold open of an animated history video about winter before electricity. Copy each prompt into an image generator, tick it off, and see which reference images to attach. Mustard and navy page with a cartoon character in a knit beanie. Also known as a storyboard or prompt sheet.">
<meta name="viewport" content="width=device-width,initial-scale=1"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Barlow:wght@400;500;700;800&display=swap">
<style>
:root{color-scheme:light dark;--bg:light-dark(#fff,#0d1726);--ink:light-dark(#101a2a,#eef3f8);--soft:light-dark(#eaf3f3,#16263a);--mut:light-dark(#4b5868,#a9b8c8);--teal:light-dark(#17686a,#5cc4c2);--line:light-dark(#cfdcdf,#2a3e55)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.5 Barlow,system-ui,sans-serif;overflow-x:clip}
.w{max-width:1100px;margin:auto;padding:0 20px}header{background:#e2a72e;color:#151515}header .w{display:grid;grid-template-columns:1.3fr 1fr;gap:20px;align-items:end}
header div div{padding:44px 0}h1{font-size:clamp(34px,6vw,52px);line-height:1.05;margin:0 0 14px;font-weight:800;text-wrap:balance}header p{margin:0;max-width:46ch;font-weight:500}header img{display:block;width:100%;max-width:330px;margin:20px auto 0}
h2{font-size:30px;line-height:1.1;margin:0 0 10px;font-weight:800}section{padding:44px 0}.s{background:var(--soft)}p{max-width:68ch}ol{padding-left:1.3em;max-width:68ch}li{margin:6px 0}
.f{width:100%;border-radius:10px;display:block}.sheet{display:grid;grid-template-columns:1fr 1fr;gap:24px;align-items:center}
article{border-top:1px solid var(--line);padding:20px 0;display:grid;grid-template-columns:86px 1fr;gap:4px 18px}article.done{opacity:.5}
article b{font-size:24px;font-weight:800;line-height:1.1}small{display:block;color:var(--mut);font-size:14px;font-weight:400}h3{font-size:20px;line-height:1.3;margin:0 0 6px;font-weight:700}
.p{font-size:16px;color:var(--mut);margin:0 0 12px}.a{color:var(--teal);font-weight:700;margin:0 0 8px;font-size:16px}.row{display:flex;flex-wrap:wrap;gap:10px 18px;align-items:center}
button{font:700 16px Barlow,sans-serif;min-height:44px;padding:0 20px;border:0;border-radius:8px;background:#17686a;color:#fff;cursor:pointer}label{display:flex;gap:8px;align-items:center;min-height:44px;cursor:pointer}input{width:20px;height:20px;accent-color:#17686a}
:focus-visible{outline:3px solid #e2a72e;outline-offset:2px}#c{position:sticky;top:0;background:var(--bg);padding:10px 0;font-weight:700;border-bottom:1px solid var(--line)}
@media(max-width:640px){header .w,.sheet{grid-template-columns:1fr}header div div{padding:32px 0 0}header img{max-width:230px}article{grid-template-columns:1fr}}
</style></head><body>
<header><div class="w"><div><h1>Cold open: 23 images to make in Flow</h1><p>24 shots, about 68 seconds. Make the six reference images first, then work down the list. Each prompt is complete, so copy and paste it as it is.</p></div><img src="hero.png" alt="Dud: a stick figure with a mustard beanie, messy brown hair and a teal scarf"></div></header>
<section><div class="w sheet"><div><h2>Meet Dud</h2><p>A deadpan winter expert who is always a little too cold. The burnt match in his beanie never lights. His body is a single line, so the detailed backgrounds stand out. Colours: mustard brown #A9853F, grey teal #4F6767, dark brown #4A2F25, off-white #FAEBD5.</p><p>To save a picture, right-click it, or press and hold on a phone.</p></div><img class="f" src="faces.png" alt="Four expressions: deadpan, doubtful, freezing, alarmed"></div></section>
<section class="s"><div class="w"><h2>How to use this</h2><ol><li>Choose image generation, not video, and 16:9 landscape.</li><li>Attach the images named on the shot before you paste the prompt. The five STYLE images are in the chat with Claude. They set the drawing quality, so never skip them.</li><li>Pick the highest-quality image model and the largest download size that Flow offers you.</li><li>Check each result: line body, black circle hands, no nose, a detailed background, no stray letters.</li><li>Save with the shot number as the file name, such as 001.png.</li></ol></div></section>
<section><div class="w"><h2>1. Reference images</h2><p>These keep the people and places the same from shot to shot.</p><div class="sheet"><img class="f" src="dud_reference.png" alt="Dud reference drawing to attach"><p>Attach this drawing when you make the first reference below.</p></div><br><div id="q"></div></div></section>
<section><div class="w"><h2>2. Shots</h2><p>Times are estimates at 169 words per minute. Your recorded voice sets the final cuts.</p><div id="c" aria-live="polite"></div><div id="s"></div></div></section>
<script>{
const Q='''+J(Q)+''',S='''+J(D)+''',N='''+J(names)+''';let ok={};try{ok=JSON.parse(localStorage.dudCold2||'{}')}catch(e){}
const all=[...Q,...S],row=x=>`<article id="a${x.id}"><div><b>${x.id.replace('ref_','')}</b>${x.t?`<small>${x.t}, ${x.d} s</small>`:''}</div><div><h3>${x.n}</h3>${x.r.length?`<p class="a">Attach: ${x.r.map(r=>N[r]?r+' ('+N[r]+')':r).join(' + ')}</p>`:''}${x.p?`<p class="p">${x.p.split(' STYLE: ')[0].replace('SCENE: ','')}</p><div class="row"><button id="b${x.id}" data-i="${x.id}">Copy prompt</button><label><input type="checkbox" id="k${x.id}" data-k="${x.id}">Done, saved as ${x.id}.png</label></div>`:'<p class="p">No image needed. This is a note card that Claude builds in the edit, with exact text.</p>'}</div></article>`;
q.innerHTML=Q.map(row).join('');s.innerHTML=S.map(row).join('');
const show=()=>{const m=S.filter(x=>x.p);c.textContent=m.filter(x=>ok[x.id]).length+' of '+m.length+' shots done';all.forEach(x=>{document.getElementById('a'+x.id).classList.toggle('done',!!ok[x.id]);const k=document.getElementById('k'+x.id);if(k)k.checked=!!ok[x.id]})};show();
document.addEventListener('change',e=>{const k=e.target.dataset.k;if(k){ok[k]=e.target.checked;try{localStorage.dudCold2=JSON.stringify(ok)}catch(e){}show()}});
document.addEventListener('click',async e=>{const i=e.target.dataset.i;if(!i)return;const b=e.target,x=all.find(y=>y.id===i);try{await navigator.clipboard.writeText(x.p);b.textContent='Copied'}catch(_){const t=document.createElement('textarea');t.value=x.p;b.after(t);t.select();b.textContent=document.execCommand('copy')?'Copied':'Select and copy';if(b.textContent==='Copied')t.remove()}setTimeout(()=>b.textContent='Copy prompt',1800)});
}</script></body></html>''')
