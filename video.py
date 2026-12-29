#!/usr/bin/env python3
"""Hace un video vertical de Arrebol (1080x1920, 30 fps, con música propia).
Uso: python3 video.py guion.json salida.mp4 [--cuadros carpeta]
guion.json: {"gancho": "...", "foto_gancho": "i-labio-brillo", "ids": ["at-lapiz", ...], "cierre": "...", "semilla": 1}
Lee precios y fotos de productos.js (carpeta TIENDA). Suma sola el total."""
import sys,json,subprocess,os,math,tempfile
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
T=os.environ.get('TIENDA','/home/claude/arrebol-maquillaje');W,H,FPS=1080,1920,30
g=json.load(open(sys.argv[1]));out=sys.argv[2]
P=json.loads(subprocess.check_output(['node','-e','global.window={};require(process.argv[1]);console.log(JSON.stringify(window.PRODUCTOS))',os.path.abspath(T)+'/productos.js']))
P={p['id']:p for p in P};L=[P[i] for i in g['ids']]
GF='/usr/share/fonts/truetype/google-fonts/';IN='/usr/share/fonts/opentype/inter/'
def lora(s):
    f=ImageFont.truetype(GF+'Lora-Variable.ttf',s);f.set_variation_by_axes([700]);return f
inter=lambda s,w='SemiBold':ImageFont.truetype(f'{IN}InterDisplay-{w}.otf',s)
VINO,ROJO,ROSA=(74,14,34),(201,16,43),(248,213,211)
plata=lambda n:'$'+f'{n:,}'.replace(',','.')
def cubre(f,w,h):
    im=Image.open(f'{T}/img/{f}.jpg').convert('RGB');k=max(w/im.width,h/im.height)*1.12
    return im.resize((round(im.width*k),round(im.height*k)),Image.LANCZOS)
def zoom(im,w,h,t,s=1):
    # acercamiento suave
    k=1-.1*(t if s>0 else 1-t);cw,ch=w*k*1.0,h*k*1.0
    x,y=(im.width-cw)/2,(im.height-ch)/2
    return im.transform((w,h),Image.EXTENT,(x,y,x+cw,y+ch),Image.BILINEAR)
def parte(d,t,f,w):
    r=[];l=''
    for p in t.split():
        n=(l+' '+p).strip()
        if d.textlength(n,font=f)>w and l:r.append(l);l=p
        else:l=n
    return r+[l]
def texto(d,t,x,y,f,c,w,esp=1.12):
    for l in parte(d,t,f,w):d.text((x,y),l,font=f,fill=c);y+=int(f.size*esp)
    return y
ease=lambda t:1-(1-min(max(t,0),1))**3
trazo=Image.open(f'{T}/img/trazo-rojo.webp').convert('RGBA')
def capa():return Image.new('RGBA',(W,H),(0,0,0,0))
def pega(fr,c,dy=0,a=1):
    if a<=0:return
    if a<1:
        c=c.copy();c.putalpha(c.getchannel('A').point(lambda v:int(v*a)))
    fr.paste(c,(0,int(dy)),c)
# --- escenas: (segundos, función cuadro(t segundos)->imagen)
E=[]
def gancho():
    im=cubre(g['foto_gancho'],W,H);sh=Image.linear_gradient('L').resize((W,H)).point(lambda v:int(40+v*.72))
    vino=Image.new('RGB',(W,H),VINO);c=capa();d=ImageDraw.Draw(c);f=lora(118)
    n=len(parte(d,g['gancho'],f,840));texto(d,g['gancho'],80,1480-n*132,f,'white',840)
    def q(t):
        fr=zoom(im,W,H,t/1.9);fr.paste(vino,(0,0),sh);pega(fr,c,40*(1-ease(t/.35)),1 if t<.02 else .35+.65*ease(t/.3));return fr
    E.append((1.9,q))
def producto(i,p,antes):
    AL=1230;im=cubre(p['f'][0],W,AL);fondo=[(252,236,234),(211,200,245),(248,213,211)][i%3]
    a=capa();d=ImageDraw.Draw(a);d.text((80,AL+56),p['b'],font=inter(46,'Medium'),fill=(122,68,82))
    nom=p['n'].split(',')[0];sub=p['n'].split(',')[1].strip() if ',' in p['n'] else ('' if p['x'].split()[0].lower() in p['n'].lower() else p['x'])
    y=texto(d,nom,80,AL+116,lora(80 if len(nom)<24 else 66),VINO,860,1.1);d.text((80,y+8),sub,font=inter(44,'Regular'),fill=VINO)
    b=capa();d=ImageDraw.Draw(b);f=inter(104,'Bold');w=d.textlength(plata(p['p']),font=f)
    d.rounded_rectangle((60,AL-150,60+w+90,AL+4),77,fill=ROJO);d.text((105,AL-146),plata(p['p']),font=f,fill='white')
    fc=inter(42,'Medium');fn=inter(58,'Bold')
    def q(t):
        fr=Image.new('RGB',(W,H),fondo);fr.paste(zoom(im,W,AL,t/1.7,1 if i%2 else -1),(0,0))
        if p.get('il'):
            d=ImageDraw.Draw(fr,'RGBA');d.rounded_rectangle((60,150,372,210),30,fill=(255,255,255,225));d.text((86,158),'Foto ilustrativa',font=inter(36,'Medium'),fill=VINO)
        pega(fr,a,0,1);pega(fr,b,60*(1-ease((t-.1)/.3)),ease((t-.1)/.2))
        s=antes+int(p['p']*ease((t-.25)/.5));d=ImageDraw.Draw(fr);x=940
        d.text((x,AL+56),plata(s),font=fn,fill=ROJO,anchor='ra');d.text((x-d.textlength(plata(s),font=fn)-16,AL+70),'Llevas',font=fc,fill=VINO,anchor='ra')
        return fr
    E.append((1.7,q))
def total(s):
    tz=trazo.resize((1000,int(trazo.height*1000/trazo.width)),Image.LANCZOS).rotate(6,expand=True,resample=Image.BICUBIC)
    a=capa();d=ImageDraw.Draw(a);d.text((W/2,560),f'{len(L)} productos',font=lora(92),fill=VINO,anchor='ma')
    d.text((W/2,1300),'más el envío a tu ciudad',font=inter(48,'Medium'),fill=VINO,anchor='ma')
    b=capa();ImageDraw.Draw(b).text((W/2,960),plata(s),font=inter(190,'ExtraBold'),fill='white',anchor='mm')
    def q(t):
        fr=Image.new('RGB',(W,H),ROSA);k=ease(t/.35);w=max(1,int(tz.width*k))
        c=tz.crop((0,0,w,tz.height));fr.paste(c,((W-tz.width)//2,960-tz.height//2),c)
        pega(fr,a,0,1);pega(fr,b,0,ease((t-.2)/.2));return fr
    E.append((1.7,q))
def cierre():
    tz=trazo.resize((760,int(trazo.height*760/trazo.width)),Image.LANCZOS)
    a=capa();a.paste(tz,((W-760)//2,430),tz);d=ImageDraw.Draw(a);d.text((W/2-20,430+tz.height/2),'Arrebol',font=lora(150),fill='white',anchor='mm')
    f=lora(82);ls=parte(d,g['cierre'],f,820);y=880
    for l in ls:d.text((W/2,y),l,font=f,fill=VINO,anchor='ma');y+=96
    d.text((W/2,y+210),g.get('pie','Tienda de Medellín'),font=inter(46,'Medium'),fill=(122,68,82),anchor='ma')
    b=capa();d=ImageDraw.Draw(b);t0='arrebol-maquillaje.netlify.app';f=inter(50,'SemiBold');w=d.textlength(t0,font=f)
    d.rounded_rectangle((W/2-w/2-46,y+60,W/2+w/2+46,y+170),55,fill=VINO);d.text((W/2,y+115),t0,font=f,fill='white',anchor='mm')
    def q(t):
        fr=Image.new('RGB',(W,H),(252,236,234));pega(fr,a,30*(1-ease(t/.35)),max(.3,ease(t/.3)));pega(fr,b,30*(1-ease((t-.35)/.3)),ease((t-.35)/.25));return fr
    E.append((2.8,q))
gancho();s=0
for i,p in enumerate(L):producto(i,p,s);s+=p['p']
total(s);cierre()
if '--cuadros' in sys.argv:
    d=sys.argv[sys.argv.index('--cuadros')+1];os.makedirs(d,exist_ok=True)
    for i,(n,q) in enumerate(E):q(n*.75).save(f'{d}/{i:02}.png')
    sys.exit()
# --- música propia: bombo, palmas, platillo, bajo y pulsación
def musica(dur,sem):
    sr=44100;n=int(dur*sr);x=np.zeros(n);r=np.random.default_rng(sem);bpm=[106,112,118][sem%3];b=60/bpm
    def pon(t,s,v):
        i=int(t*sr)
        if i<n:m=min(len(s),n-i);x[i:i+m]+=s[:m]*v
    tt=lambda d:np.arange(int(d*sr))/sr
    k=tt(.28);bom=np.sin(2*np.pi*(48*k+9*(1-np.exp(-k*28))))*np.exp(-k*13)
    c=tt(.16);pal=np.diff(r.normal(size=len(c)),prepend=0)*np.exp(-c*26);h=tt(.05);pla=np.diff(r.normal(size=len(h)),prepend=0)*np.exp(-h*90)
    ac=[[0,4,7,11],[-3,0,4,7],[5,9,12,16],[7,11,14,17]];raiz=220*2**([0,2,-2][sem%3]/12)
    nota=lambda f,d,a:(np.sin(2*np.pi*f*tt(d))+.35*np.sin(4*np.pi*f*tt(d))+.12*np.sin(6*np.pi*f*tt(d)))*np.exp(-tt(d)*a)
    for j in range(int(dur/b)+1):
        t=j*b;ch=ac[(j//4)%4]
        pon(t,bom,.75);pon(t+b/2,pla,.16);pon(t+b/4,pla,.07);pon(t+.75*b,pla,.09)
        if j%2:pon(t,pal,.2)
        pon(t+b/2,nota(raiz/4*2**(ch[0]/12),b*.45,5),.4)
        for m in range(4):
            if r.random()<.8:pon(t+m*b/4,nota(raiz*2*2**(ch[(j+m*2)%4]/12),.35,9),.13)
    f=int(.5*sr);x[-f:]*=np.linspace(1,0,f);x=np.tanh(x*1.1);x=x/np.abs(x).max()*.8
    return (np.repeat(x[:,None],2,1)*32767).astype('<i2')
tmp=tempfile.mkdtemp();dur=sum(round(n*FPS) for n,_ in E)/FPS
import wave
with wave.open(tmp+'/m.wav','wb') as w:w.setnchannels(2);w.setsampwidth(2);w.setframerate(44100);w.writeframes(musica(dur,g.get('semilla',1)).tobytes())
part=tmp+'/v.mp4'
ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',tmp+'/m.wav','-c:v','libx264','-crf','19','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',part],stdin=subprocess.PIPE)
for n,q in E:
    for k in range(round(n*FPS)):ff.stdin.write(q(k/FPS).tobytes())
ff.stdin.close();assert ff.wait()==0
os.replace(part,out) if os.stat(tmp).st_dev==os.stat(os.path.dirname(os.path.abspath(out))).st_dev else __import__('shutil').move(part,out)
print(out,round(dur,1),'s',plata(s))
