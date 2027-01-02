import json
from shots import *
T=timeline();by={x['id']:x for x in T};ends=[a for a,_ in CH[1:]]+[len(T)]
at=lambda sty,refs:[f'STYLE {sty} ({SNAME[sty]})']+refs
def row(x):
    o=dict(id=x['id'],n=x['text'],t=f"{int(x['t']//60)}:{int(x['t']%60):02d}",d=round(x['d'],1),r=[],p=None,s=x['scene'])
    if x['scene']: o['r']=at(x['sty'],[('image '+r if r.isdigit() else r) for r in x['refs']]);o['p']=prompt(x['scene'])
    else: o['note']=f"No new image. Reuses {x['same']}." if x.get('same') else 'No image needed. Claude builds this card with exact text: '+' / '.join(([x['head']] if x.get('head') else [])+x['lines'])
    return o
Q=[dict(id='ref_'+a,n=b,r=at(c,['the Dud drawing above'] if a=='DUD' else []),p=prompt(d),s=d) for a,b,c,d in R]
C=[dict(t=t,i=f'part{k+1}',rows=[row(x) for x in T[a:e]]) for k,((a,t),e) in enumerate(zip(CH,ends))]
names={a:b for a,b,_,_ in R};J=lambda x:json.dumps(x,ensure_ascii=False).replace('<','\\u003c')
n=sum(1 for x in T if x['scene'])
base=open('../page/index.html').read();css=base[base.index('<style>'):base.index('</style>')]
open('page/index.html','w').write(f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Food before fridges: image prompts</title>
<meta name="claude:search" content="Shot list of image prompts for an animated history video about keeping food cold before refrigerators. Copy each prompt into an image generator, attach the named reference images and tick it off. Mustard and navy page with a cartoon character in a knit beanie. Also known as a storyboard or prompt sheet.">
<meta name="viewport" content="width=device-width,initial-scale=1"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Barlow:wght@400;500;700;800&display=swap">
{css}
nav{{display:flex;gap:8px;overflow-x:auto;padding:10px 0;white-space:nowrap}}nav a{{flex:none;color:var(--teal);font-weight:700;text-decoration:none;min-height:44px;display:flex;align-items:center;padding:0 14px;background:var(--soft);border-radius:8px}}html{{scroll-padding-top:70px}}#c{{z-index:2}}.part{{padding-top:34px}}
</style></head><body>
<header><div class="w"><div><h1>Food before fridges: {n} images to make in Flow</h1><p>{len(T)} shots, timed to your recording (8:09). Make the nine reference images first, then work down the list. Each prompt is complete, so copy and paste it as it is.</p></div><img src="hero.png" alt="Dud: a stick figure with a mustard beanie, messy brown hair and a teal scarf"></div></header>
<section class="s"><div class="w"><h2>Start with three tests</h2><ol><li><a href="#aref_DUD">DUD</a>, the main character.</li><li><a href="#a013">Shot 013</a>, Dud as Bill on his porch.</li><li><a href="#aref_R1">R1</a>, the farmhouse kitchen.</li></ol><p>Send those three to Claude before you make the rest, so any problem in the prompts is fixed once.</p></div></section>
<section><div class="w"><h2>For every image</h2><ol><li>Choose image generation, not video, and 16:9 landscape, with the best model and largest download Flow offers.</li><li>Attach the images named on the shot, then paste the prompt. The six STYLE images are in the chat with Claude. They set the drawing quality, so never skip them.</li><li>Check the result: line body, black circle hands, no nose, a detailed background, no stray letters.</li><li>Save with the number shown, such as 001.png.</li></ol></div></section>
<section class="s"><div class="w"><h2>Reference images</h2><p>These keep the people and places the same from shot to shot.</p><div class="sheet"><img class="f" src="dud_reference.png" alt="Dud reference drawing to attach"><p>Attach this drawing when you make the DUD reference. To save it, right-click, or press and hold on a phone.</p></div><br><div id="q"></div></div></section>
<section><div class="w"><h2>Shots</h2><nav id="v" aria-label="Parts"></nav><div id="c" aria-live="polite"></div><div id="s"></div></div></section>
<script>{{
const Q={J(Q)},C={J(C)},N={J(names)},S=C.flatMap(x=>x.rows);let ok={{}};try{{ok=JSON.parse(localStorage.dudFood||'{{}}')}}catch(e){{}}
'''+'''const all=[...Q,...S],row=x=>`<article id="a${x.id}"><div><b>${x.id.replace('ref_','')}</b>${x.t?`<small>${x.t}, ${x.d} s</small>`:''}</div><div><h3>${x.n}</h3>${x.r.length?`<p class="a">Attach: ${x.r.map(r=>N[r]?r+' ('+N[r]+')':r).join(' + ')}</p>`:''}${x.p?`<p class="p">${x.s}</p><div class="row"><button id="b${x.id}" data-i="${x.id}">Copy prompt</button><label><input type="checkbox" id="k${x.id}" data-k="${x.id}">Done, saved as ${x.id}.png</label></div>`:`<p class="p">${x.note}</p>`}</div></article>`;
q.innerHTML=Q.map(row).join('');v.innerHTML=C.map(x=>`<a href="#${x.i}">${x.t}</a>`).join('');s.innerHTML=C.map(x=>`<div class="part" id="${x.i}"><h2>${x.t}</h2>${x.rows.map(row).join('')}</div>`).join('');
const show=()=>{const m=S.filter(x=>x.p);c.textContent=m.filter(x=>ok[x.id]).length+' of '+m.length+' shots done';all.forEach(x=>{document.getElementById('a'+x.id).classList.toggle('done',!!ok[x.id]);const k=document.getElementById('k'+x.id);if(k)k.checked=!!ok[x.id]})};show();
document.addEventListener('change',e=>{const k=e.target.dataset.k;if(k){ok[k]=e.target.checked;try{localStorage.dudFood=JSON.stringify(ok)}catch(e){}show()}});
document.addEventListener('click',async e=>{const i=e.target.dataset.i;if(!i)return;const b=e.target,x=all.find(y=>y.id===i);try{await navigator.clipboard.writeText(x.p);b.textContent='Copied'}catch(_){const t=document.createElement('textarea');t.value=x.p;b.after(t);t.select();b.textContent=document.execCommand('copy')?'Copied':'Select and copy';if(b.textContent==='Copied')t.remove()}setTimeout(()=>b.textContent='Copy prompt',1800)});
}</script></body></html>''')
