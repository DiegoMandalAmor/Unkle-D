"""Writes page/index.html (the Flow to-do page) and page/kit/ (pictures to attach). Only pictures that are still missing are listed."""
import json,glob,os,shutil,html,zipfile
from shots import *
T=timeline();by={x['id']:x for x in T};P=H+'/page'
have={os.path.basename(f)[:-4]:f for f in glob.glob(H+'/images/*.jpg')}
KIT={'STYLE-A':('013','outdoors'),'STYLE-B':('006','people'),'STYLE-C':('003','diagrams'),'STYLE-D':('008','close-ups'),'STYLE-E':('001','snow'),'DUD':('ref_DUD','main character'),'R1':('ref_R1','1850s kitchen'),'013':('013','Dud in a scene')}
KIT.pop('013')
STY={1:'STYLE-A',2:'STYLE-B',3:'STYLE-A',4:'STYLE-C',5:'STYLE-D',6:'STYLE-E'}
NAME={'071':'the frozen lake','110':'TUDOR','125':'THE ICEMAN and his wagon','116':'the town street','135':'the 1930 kitchen','140':'the modern kitchen','001':'the ship',**{r[0]:r[1].lower() for r in R}}
fid=lambda r:r if r.isdigit() else ('ref_'+r)
def item(i,scene,sty,refs,why,t=None):
    at=[STY[sty]]+refs
    say=['Attached image 1 is the STYLE image.']
    for n,r in enumerate(refs,2):
        say.append(f'Attached image {n} is DUD, the character.' if r=='DUD' else f'Attached image {n} shows {NAME[r]}: keep the same place, people and objects, seen from the angle described below.')
    return dict(id=i,file=i+'.jpg',at=at,why=why,t=t,p=' '.join(say)+' '+prompt(scene))
first=['011','071','110','125','116','135','140']
todo=[item('ref_'+a,d,c,[],n) for a,n,c,d in R if 'ref_'+a not in have]
def sh(x): return item(x['id'],x['scene'],x['sty'],x['refs'],x['text'],f"{int(x['t']//60)}:{int(x['t']%60):02d}")
todo+=[sh(by[i]) for i in first if i not in have]
rest=[sh(x) for x in T if x['scene'] and x['id'] not in have and x['id'] not in first]
batches=[('Batch 1: make these first',todo)] if todo else []
# same attachments together, so they are attached once and only the prompt changes
g={}
for x in rest: g.setdefault(tuple(x['at']),[]).append(x)
for k,v in sorted(g.items(),key=lambda kv:-len(kv[1])): batches.append(('Attach '+' + '.join(k),v))
shutil.rmtree(P+'/kit',ignore_errors=True);os.makedirs(P+'/kit')
for k,(i,_) in KIT.items(): shutil.copy(have[i],f'{P}/kit/{k}.jpg')
with zipfile.ZipFile(H+'/out/flow-kit.zip','w') as z:
    for k in KIT: z.write(f'{P}/kit/{k}.jpg',f'flow-kit/{k}.jpg')
n=sum(len(v) for _,v in batches);e=html.escape
def art(x): return f'''<article id="a{x['id']}"><div class="top"><label><input type="checkbox" data-k="{x['id']}"> <b>{x['file']}</b></label><button data-i="{x['id']}">Copy prompt</button></div><p>{e(x['why'])}{' <span>('+x['t']+')</span>' if x['t'] else ''}</p><p class="at">Attach in this order: <b>{e(', '.join(x['at']))}</b></p></article>'''
body=''.join(f'<section><h2>{e(t)} <span>({len(v)})</span></h2><div class="grid">'+''.join(map(art,v))+'</div></section>' for t,v in batches)
kit=''.join(f'<figure><img src="kit/{k}.jpg" alt="{k}: {d}"><figcaption><b>{k}</b> {d}</figcaption></figure>' for k,(_,d) in KIT.items())
data=json.dumps({x['id']:x['p'] for _,v in batches for x in v},ensure_ascii=False).replace('<','\\u003c')
open(P+'/index.html','w').write(f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Food before fridges: image prompts</title>
<meta name="viewport" content="width=device-width,initial-scale=1"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Barlow:wght@400;500;700;800&display=swap">
<style>:root{{--bg:#fbf6ec;--ink:#1f2933;--mut:#5b6570;--card:#fff;--line:#ddd3c0;--teal:#1f5f66;--on:#fff}}
@media(prefers-color-scheme:dark){{:root{{--bg:#171c21;--ink:#f0ebe0;--mut:#a9b2ba;--card:#222930;--line:#39434d;--teal:#8cc9cf;--on:#10181b}}}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--ink);font:400 17px/1.5 Barlow,system-ui,sans-serif}}main{{max-width:1080px;margin:auto;padding:32px 20px 80px}}
h1{{font-size:clamp(28px,5vw,42px);line-height:1.1;font-weight:800;margin:0 0 12px}}h2{{font-size:22px;margin:40px 0 12px;line-height:1.25}}h2 span,p span{{color:var(--mut);font-weight:400}}p{{margin:0 0 8px;max-width:68ch}}li{{margin:6px 0;max-width:68ch}}
.bar{{position:sticky;top:env(safe-area-inset-top,0);background:var(--bg);border-bottom:1px solid var(--line);padding:12px 0;font-weight:700;z-index:2}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,320px),1fr));gap:12px}}article{{background:var(--card);border:1px solid var(--line);border-radius:8px;padding:14px;min-width:0}}article.done{{opacity:.5}}article p{{font-size:16px}}.at{{color:var(--mut);margin:0}}
.top{{display:flex;justify-content:space-between;align-items:center;gap:8px;margin-bottom:8px}}label{{display:flex;align-items:center;gap:8px;min-height:44px}}input{{width:22px;height:22px;accent-color:var(--teal)}}
button{{font:700 16px Barlow,sans-serif;background:var(--teal);color:var(--on);border:0;border-radius:6px;padding:0 14px;min-height:44px;cursor:pointer}}button:focus-visible,input:focus-visible{{outline:3px solid var(--ink);outline-offset:2px}}
.kit{{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:12px}}figure{{margin:0}}figure img{{width:100%;border-radius:6px;display:block}}textarea{{width:100%;height:120px;margin-top:8px}}</style></head><body><main>
<h1>{n} images left to make in Flow</h1><p>The other shots are finished, or reuse a picture from this list.</p>
<h2>How to do it</h2><ol><li>Save the {len(KIT)} pictures below. They are also in the flow-kit.zip file Claude sent.</li><li>In Flow choose image, 16:9 landscape, and a model that shows 0 credits.</li><li>Attach the pictures named on the card, in that order. Paste the prompt.</li><li>Save the result with the file name on the card. PNG or JPG are both fine.</li><li>Send Batch 1 to Claude before you start the others. They are attached to many later images.</li></ol>
<h2>Pictures to attach</h2><div class="kit">{kit}</div><div class="bar" id="c" aria-live="polite"></div>{body}</main>
<script>const P={data};'''+'''let ok={};try{ok=JSON.parse(localStorage.dudFlow2||'{}')}catch(e){}
const B=[...document.querySelectorAll('[data-k]')],show=()=>{B.forEach(b=>{b.checked=!!ok[b.dataset.k];b.closest('article').classList.toggle('done',b.checked)});document.getElementById('c').textContent=B.filter(b=>b.checked).length+' of '+B.length+' made'};show();
document.addEventListener('change',e=>{const k=e.target.dataset.k;if(k){ok[k]=e.target.checked;try{localStorage.dudFlow2=JSON.stringify(ok)}catch(_){}show()}});
document.addEventListener('click',async e=>{const b=e.target,i=b.dataset.i;if(!i)return;try{await navigator.clipboard.writeText(P[i]);b.textContent='Copied'}catch(_){let t=b.closest('article').querySelector('textarea');if(!t){t=document.createElement('textarea');t.setAttribute('aria-label','Prompt');t.readOnly=true;b.closest('article').append(t)}t.value=P[i];t.select();b.textContent=document.execCommand('copy')?'Copied':'Copy below'}setTimeout(()=>b.textContent='Copy prompt',1800)});</script></body></html>''')
print(n,'to make;',len(batches),'batches',[(t,len(v)) for t,v in batches])
