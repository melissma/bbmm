#!/usr/bin/env python3
"""Prepara los datos del panel privado de Miguel Ángel. Uso: TIENDA=<carpeta de la tienda> python3 panel.py /tmp/panel
Deja en esa carpeta SOLO lo que hay que subir: estado.json (conteos, productos y calendario), minis.json (fotos) y, si hay videos nuevos o
cambiados, lotes v-*.json (4 videos livianos cada uno) y p-*.json (sus portadas). panel.json recuerda qué video está en qué lote: súbelo a la rama.
Nunca poner aquí costos ni surtidores: el repositorio es público."""
import base64,json,os,subprocess,sys,tempfile
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime,timezone,timedelta
from io import BytesIO
from PIL import Image
A=os.path.dirname(os.path.abspath(__file__));T=os.environ.get('TIENDA','/home/claude/arrebol-maquillaje');D=sys.argv[1];os.makedirs(D,exist_ok=True);ah=datetime.now(timezone(timedelta(hours=-5)))
C=json.load(open(A+'/catalogo.json',encoding='utf8'));K=json.load(open(A+'/videos/calendario.json',encoding='utf8'));M=json.load(open(A+'/panel.json')) if os.path.exists(A+'/panel.json') else {}
b64=lambda b:base64.b64encode(b).decode();guarda=lambda n,o:json.dump(o,open(f'{D}/{n}','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
fs={f for p in C['productos'] for f in p['f'][:1]}|{f[:-4] for f in os.listdir(T+'/img') if f.startswith('i-')}|{f[:-4] for f in os.listdir(A+'/img') if f.endswith('.jpg')};mi={}
for f in sorted(fs):
    r=f'{A}/img/{f}.jpg' if f.startswith('n-') else f'{T}/img/{f}.jpg'
    if os.path.exists(r):im=Image.open(r).convert('RGB');im.thumbnail((128,160));o=BytesIO();im.save(o,'JPEG',quality=62,optimize=True);mi[f]=b64(o.getvalue())
guarda('minis.json',mi)
R=lambda v:f'{A}/videos/{v}.mp4'
nu=[x['video'] for x in K if os.path.exists(R(x['video'])) and M.get(x['video'],[0,0,0])[2]!=os.path.getsize(R(x['video']))]
def h(v):
    t=tempfile.mkdtemp();q=['ffmpeg','-y','-loglevel','error']
    subprocess.run(q+['-ss','0.9','-i',R(v),'-frames:v','1','-vf','scale=240:-2','-q:v','6',t+'/a.jpg'],check=True,stderr=subprocess.DEVNULL)
    subprocess.run(q+['-i',R(v),'-vf','scale=432:-2,fps=24','-c:v','libx264','-preset','veryfast','-crf','29','-pix_fmt','yuv420p','-c:a','aac','-b:a','80k','-ac','1','-movflags','+faststart',t+'/a.mp4'],check=True,stderr=subprocess.DEVNULL)
    return v,b64(open(t+'/a.jpg','rb').read()),b64(open(t+'/a.mp4','rb').read())
with ThreadPoolExecutor(2) as X:H=list(X.map(h,nu))
s=ah.strftime('%m%d%H%M')
if H:guarda(f'p-{s}.json',{v:p for v,p,_ in H})
for i in range(0,len(H),4):
    n=f'v-{s}-{i//4:02}.json';guarda(n,{v:m for v,_,m in H[i:i+4]})
    for v,_,_ in H[i:i+4]:M[v]=[n,f'p-{s}.json',os.path.getsize(R(v))]
json.dump(M,open(A+'/panel.json','w'),indent=0)
guarda('estado.json',{'fecha':ah.isoformat(timespec='minutes'),'productos':[{k:p[k] for k in p if k in('id','a','v','s','k','w','b','n','c','p','x','d','f','il','ag','off','man','t','z','r','o')} for p in C['productos']],'videos':[{**x,**({'l':M[x['video']][0],'q':M[x['video']][1]} if x['video'] in M else {})} for x in K],'fotos':sorted(f for f in mi if f[:2] in('i-','n-'))})
print(len(K),'videos,',len(H),'nuevos;',len(mi),'fotos. Subir:',' '.join(sorted(os.listdir(D))))
