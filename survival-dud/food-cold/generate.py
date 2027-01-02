"""python3 generate.py DUD R1 013 ...  Makes images with Gemini (paid: about $0.05 each at 2K).
The key is added by the proxy. STYLE_DIR holds STYLE_1_*.png .. STYLE_6_*.png. Existing images are skipped unless --redo."""
import sys,os,glob,base64,json,subprocess as sp,tempfile,time
from concurrent.futures import ThreadPoolExecutor
from shots import *
MODEL='gemini-nano-banana-2.1';URL=f'https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent'
T={x['id']:x for x in timeline()};RR={r[0]:r for r in R};SD=os.environ['STYLE_DIR'];LOG=H+'/images/log.jsonl'
find=lambda i:next(iter(sorted(glob.glob(f'{H}/images/{i}.*'))),None)
name=lambda i:'ref_'+i if i in RR else i
def small(p):  # inputs as 1600 px JPEG
    return base64.b64encode(sp.check_output(['ffmpeg','-v','error','-i',p,'-vf',"scale='min(1600,iw)':-2",'-q:v','2','-f','mjpeg','-'])).decode()
def job(i):
    if i in RR: _,_,sty,scene=RR[i];refs=[]
    else: x=T[i];sty,scene,refs=x['sty'],x['scene'],x['refs']
    a=[('STYLE reference (copy only the drawing style)',glob.glob(f'{SD}/STYLE_{sty}_*.png')[0])]
    if i=='DUD': a.append(('DUD character drawing',H+'/../character/dud_reference.png'))
    for r in refs:
        p=find(name(r));assert p,f'{i} needs {r} first'
        a.append((f'{r} reference: '+(RR[r][1] if r in RR else 'earlier shot, keep the same place or object'),p))
    return a,prompt(scene)
def make(i):
    if find(name(i)) and '--redo' not in sys.argv: return i,'exists'
    try: a,t=job(i)
    except AssertionError as e: return i,str(e)
    parts=[]
    for n,(l,p) in enumerate(a,1): parts+=[{'text':f'Attached image {n}: {l}'},{'inlineData':{'mimeType':'image/jpeg','data':small(p)}}]
    body={'contents':[{'role':'user','parts':parts+[{'text':t}]}],'generationConfig':{'responseModalities':['IMAGE'],'imageConfig':{'aspectRatio':'16:9','imageSize':'2K'}}}
    with tempfile.NamedTemporaryFile('w',suffix='.json') as f:
        json.dump(body,f);f.flush()
        for k in range(3):
            r=sp.run(['curl','-sS','--max-time','170','-w','\n%{http_code}','-H','x-goog-api-key: placeholder','-H','Content-Type: application/json','--data-binary','@'+f.name,URL],capture_output=True,text=True)
            b,_,c=r.stdout.rpartition('\n')
            if c not in('429','503'): break   # only retry refusals that are not billed
            time.sleep(8*(k+1))
    if c!='200': return i,f'HTTP {c} {b[:500]} {r.stderr[:200]}'
    d=json.loads(b);im=[p['inlineData'] for z in d.get('candidates',[]) for p in z.get('content',{}).get('parts',[]) if 'inlineData' in p and not p.get('thought')]
    with open(LOG,'a') as L: L.write(json.dumps({'id':i,'usage':d.get('usageMetadata')})+'\n')
    if not im: return i,'no image '+json.dumps(d)[:500]
    for o in glob.glob(f'{H}/images/{name(i)}.*'): os.remove(o)
    p=f"{H}/images/{name(i)}.{'png' if 'png' in im[-1]['mimeType'] else 'jpg'}";open(p,'wb').write(base64.b64decode(im[-1]['data']))
    return i,p+' '+json.dumps(d.get('usageMetadata'))
if __name__=='__main__':
    os.makedirs(H+'/images',exist_ok=True)
    with ThreadPoolExecutor(4) as e:
        for r in e.map(make,[a for a in sys.argv[1:] if a[0]!='-']): print(*r,flush=True)
