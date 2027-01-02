"""python3 render.py [--draft]  -> out/video.mp4. Images go in images/001.png etc. Without --draft every image must exist."""
import sys,os,json,glob,subprocess as sp,numpy as np,soundfile as sf,shutil
from concurrent.futures import ThreadPoolExecutor
from shots import *
draft='--draft' in sys.argv;B=os.environ.get('BUILD',H+'/build');O=H+'/out'
os.makedirs(B,exist_ok=True);os.makedirs(O,exist_ok=True)
T=timeline();run=lambda c,**k:sp.run(c,check=True,**k)
def img(i):
    g=[f for f in glob.glob(f'{H}/images/{i}.*') if f.lower().endswith(('.png','.jpg','.jpeg','.webp'))];return g[0] if g else None
src=lambda x:x.get('same') or x['id']
miss=sorted({src(x) for x in T if not x.get('card') and not img(src(x))})
if miss and not draft: sys.exit('Missing images: '+' '.join(miss))
plan=[]
for x in T:
    if x.get('card'): plan.append({**x,'kind':'card','file':x['id']+'.png'})
    elif not img(src(x)): plan.append({**x,'kind':'ph','file':x['id']+'.png'})
    if x.get('label'): plan.append(dict(kind='label',title=x['label'][0],sub=x['label'][1],file='L'+x['id']+'.png'))
json.dump(plan,open(B+'/plan.json','w'));run(['node',H+'/cards.js',B+'/plan.json',B],env={**os.environ,'NODE_PATH':sp.getoutput('npm root -g')})
def fit(x):
    if x.get('card') or not img(src(x)): return
    cx,cy,z=x.get('crop',(.5,.5,1));w,h=1920/z,1080/z;X=min(max(cx*1920-w/2,0),1920-w);Y=min(max(cy*1080-h/2,0),1080-h)
    run(['ffmpeg','-v','error','-y','-i',img(src(x)),'-vf',f'scale=1920:1080:force_original_aspect_ratio=increase:flags=lanczos,crop=1920:1080,crop={w:.0f}:{h:.0f}:{X:.0f}:{Y:.0f},scale=1920:1080:flags=lanczos','-frames:v','1',f"{B}/{x['id']}.png"])
if '--audio' not in sys.argv:
    with ThreadPoolExecutor(4) as e: list(e.map(fit,T))
# --audio only redoes the sound. audio: voice to -14.7 LUFS (measured in stereo), steady low wind at -44 dBFS with the reference's octave levels
run(['ffmpeg','-v','error','-y','-i',H+'/audio/narration.mp3','-af','volume=-0.5dB,alimiter=limit=0.86:level=false','-ar','48000','-ac','1',B+'/v.wav'])
v,sr=sf.read(B+'/v.wav');N=int(T[-1]['f1']/FPS*sr);v=np.pad(v,(0,max(0,N-len(v))))[:N]
r=np.random.default_rng(7).standard_normal(N);f=np.maximum(np.fft.rfftfreq(N,1/sr),1)
band=[31,62,125,250,500,1000,2000,4000,8000];lv=np.array([-59,-50,-50,-51,-53,-60,-71,-79,-79.])
psd=lv-10*np.log10(np.array(band)*.707);w=np.fft.irfft(np.fft.rfft(r)*10**(np.interp(np.log2(f),np.log2(band),psd)/20),N)
w*=10**(-44/20)/np.sqrt(np.mean(w**2));t=np.arange(N)/sr;w*=np.clip((N/sr-1-t)/.5,0,1)
sf.write(B+'/mix.wav',np.repeat((v+w)[:,None],2,1),sr)
# picture: constant frames per still, rendered in 4 parallel parts cut on shot boundaries
def part(k):
    X=T[k*len(T)//4:(k+1)*len(T)//4];z=X[0]['f0'];inp=[];fc=[]
    for x in X: inp+=['-i',f"{B}/{x['id']}.png"]
    fc=''.join(f"[{i}:v]scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,setsar=1,loop={x['f1']-x['f0']-1}:1:0,settb=1/30,setpts=N[a{i}];" for i,x in enumerate(X))+''.join(f'[a{i}]' for i in range(len(X)))+f'concat=n={len(X)}:v=1:a=0[c0]';cur='c0';n=len(X);m=0
    for x in X:
        if x.get('label'):
            s0=(x['f0']-z)/FPS;inp+=['-i',f"{B}/L{x['id']}.png"]
            fc+=f";[{n+m}:v]format=rgba,loop=89:1:0,settb=1/30,setpts=N,fade=in:st=0.2:d=0.4:alpha=1,fade=out:st=2.5:d=0.33:alpha=1,setpts=PTS+{s0:.4f}/TB[l{m}];[{cur}][l{m}]overlay=eof_action=pass[c{m+1}]";m+=1;cur=f'c{m}'
    if k==0: fc+=f';[{cur}]fade=in:0:18[z0]';cur='z0'
    if k==3: fc+=f";[{cur}]fade=out:{X[-1]['f1']-z-90}:90[z3]";cur='z3'
    fc+=f';[{cur}]format=yuv420p[o]'
    run(['ffmpeg','-v','error','-y','-filter_complex_threads','1',*inp,'-filter_complex',fc,'-map','[o]','-r','30','-threads','1','-c:v','libx264','-preset','veryfast' if draft else 'medium','-crf','26' if draft else '17','-tune','animation','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',f'{B}/p{k}.mp4'])
if '--audio' not in sys.argv:
    with ThreadPoolExecutor(4) as e: list(e.map(part,range(4)))
open(B+'/l.txt','w').write(''.join(f"file 'p{k}.mp4'\n" for k in range(4)))
out=O+('/draft.mp4' if draft else '/video.mp4')
run(['ffmpeg','-v','error','-y','-f','concat','-i',B+'/l.txt','-i',B+'/mix.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart',out])
nf=int(sp.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=nb_frames','-of','csv=p=0',out]));assert nf==T[-1]['f1'],('frame count',nf,T[-1]['f1'])
print(out,nf,'frames exact; missing images:',len(miss))
