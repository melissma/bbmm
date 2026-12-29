#!/usr/bin/env python3
"""Reels de Arrebol por escenas (1080x1920, 30 fps, cortes al ritmo, música propia).
Uso: python3 viral.py guion.json salida.mp4 [--cuadros carpeta]
guion: {"bpm":120,"semilla":1,"escenas":[...]}  Escenas:
 {"t":"gancho","foto":"f-liner","txt":"..."}
 {"t":"producto","id":"rr-blush","paso":"1","tip":"...","solo":1,"foto":"opcional"}   (solo: sin contador)
 {"t":"tip","foto":"...","n":"1","txt":"...","sub":"..."}
 {"t":"lista","titulo":"...","items":["..."]}
 {"t":"elige","ids":["a","b"],"fotos":["",""]}
 {"t":"adivina","id":"..."}
 {"t":"tonos","tonos":[["Rojo","#B3121F"]]}
 {"t":"total"}
 {"t":"cierre","txt":"...","pie":"Tienda de Medellín"}
Fotos f-* en fotos/, las demás en img/ de la tienda (carpeta TIENDA). Precios de catalogo.json (los agotados u ocultos dan error a propósito)."""
import sys,json,subprocess,os,tempfile,wave,shutil
import numpy as np
from PIL import Image,ImageDraw,ImageFont
A=os.path.dirname(os.path.abspath(__file__));T=os.environ.get('TIENDA','/home/claude/arrebol-maquillaje');W,H,FPS=1080,1920,30
g=json.load(open(sys.argv[1]));out=sys.argv[2];BPM=g.get('bpm',120);B=60/BPM
P={p['id']:p for p in json.load(open(f'{A}/catalogo.json',encoding='utf8'))['productos'] if not p.get('ag') and not p.get('off')}
def lora(s):
    f=ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/Lora-Variable.ttf',s);f.set_variation_by_axes([700]);return f
inter=lambda s,w='SemiBold':ImageFont.truetype(f'/usr/share/fonts/opentype/inter/InterDisplay-{w}.otf',s)
VINO,VINO2,ROJO,ROSA,CLARO,LILA=(74,14,34),(122,68,82),(201,16,43),(248,213,211),(252,236,234),(211,200,245)
FONDOS=[CLARO,LILA,ROSA]
plata=lambda n:'$'+f'{n:,}'.replace(',','.')
ruta=lambda f:f'{A}/fotos/{f}.jpg' if f.startswith('f-') else f'{A}/img/{f}.jpg' if f.startswith('n-') else f'{T}/img/{f}.jpg'
def cubre(f,w,h,z=1.12):
    im=Image.open(ruta(f)).convert('RGB');k=max(w/im.width,h/im.height)*z
    return im.resize((round(im.width*k),round(im.height*k)),Image.LANCZOS)
def zoom(im,w,h,t,z=.1):
    t=min(max(t,0),1);k=1-z*t;cw,ch=w*k,h*k;x,y=(im.width-cw)/2,(im.height-ch)/2
    return im.transform((w,h),Image.EXTENT,(x,y,x+cw,y+ch),Image.BILINEAR)
_d=ImageDraw.Draw(Image.new('RGB',(9,9)))
def lineas(t,f,w):
    r=[];l=''
    for p in t.split():
        n=(l+' '+p).strip()
        if _d.textlength(n,font=f)>w and l:r.append(l);l=p
        else:l=n
    return r+[l]
def texto(d,t,x,y,f,c,w,e=1.12,anc='la'):
    for l in lineas(t,f,w):d.text((x,y),l,font=f,fill=c,anchor=anc);y+=int(f.size*e)
    return y
def ajusta(t,mx,w,n):
    s=mx
    while len(lineas(t,lora(s),w))>n and s>44:s-=4
    return lora(s)
ease=lambda t:1-(1-min(max(t,0),1))**3
trazo=Image.open(f'{T}/img/trazo-rojo.webp').convert('RGBA');capa=lambda:Image.new('RGBA',(W,H),(0,0,0,0))
def pega(fr,c,dy=0,a=1):
    if a<=0:return
    if a<1:c=c.copy();c.putalpha(c.getchannel('A').point(lambda v:int(v*a)))
    fr.paste(c,(0,int(dy)),c)
def pastilla(d,x,y,t,f,fondo,col,px=44,h=150):
    w=d.textlength(t,font=f);d.rounded_rectangle((x,y,x+w+2*px,y+h),h//2,fill=fondo);d.text((x+px,y+h/2),t,font=f,fill=col,anchor='lm');return w+2*px
def ilus(fr,y=170,x=60):pastilla(ImageDraw.Draw(fr),x,y,'Foto ilustrativa',inter(34,'Medium'),(255,255,255),VINO,24,58)
E=[];llevas=0;cuenta=0
def gancho(s):
    im=cubre(s['foto'],W,H,1.03);f=ajusta(s['txt'],126,860,5);ls=lineas(s['txt'],f,860);y0=1500-int(len(ls)*f.size*1.1)
    # sombra vino solo detrás del texto, para que la foto se vea
    gr=np.clip((np.arange(H)-(y0-300))/460,0,1)**1.2*.8;m=Image.fromarray((np.repeat(gr[:,None],W,1)*255).astype('uint8'));v=Image.new('RGB',(W,H),(58,8,26))
    c=capa();texto(ImageDraw.Draw(c),s['txt'],80,y0,f,'white',860,1.1);n=s.get('b',4)*B
    def q(t):
        fr=zoom(im,W,H,.55*ease(t/.4)+.45*t/n,.08);fr.paste(v,(0,0),m);pega(fr,c,34*(1-ease(t/.35)),.45+.55*ease(t/.25));return fr
    E.append((n,q))
def producto(s):
    global llevas,cuenta
    p=P[s['id']];AL=1210;im=cubre(s.get('foto') or p['f'][0],W,AL);fo=FONDOS[cuenta%3];cuenta+=1;antes=llevas;llevas+=p['p'];solo=s.get('solo')
    a=capa();d=ImageDraw.Draw(a);tip=s.get('tip');y=AL+(64 if not tip else 58)
    if tip:
        f=ajusta(tip,70,880 if not s.get('paso') else 770,2);x=80
        if s.get('paso'):d.ellipse((80,AL+54,176,AL+150),fill=VINO);d.text((128,AL+101),s['paso'],font=lora(58),fill='white',anchor='mm');x=206
        y=texto(d,tip,x,AL+58,f,VINO,W-x-140,1.08);y=max(y,AL+160)+14
        d.text((80,y),f"{p['b']}, {p['n'].split(',')[0]}",font=inter(40,'Medium'),fill=VINO2)
    else:
        n=p['n'].split(',');d.text((80,y),p['b'],font=inter(44,'Medium'),fill=VINO2);y=texto(d,n[0],80,y+58,ajusta(n[0],80,860,2),VINO,860,1.1)
        if len(n)>1:d.text((80,y+6),n[1].strip(),font=inter(42,'Regular'),fill=VINO)
    b=capa();pastilla(ImageDraw.Draw(b),60,AL-134,plata(p['p']),inter(100,'Bold'),ROJO,'white');n=s.get('b',4)*B
    def q(t):
        fr=Image.new('RGB',(W,H),fo);fr.paste(zoom(im,W,AL,ease(t/.3)*.4+t/n*.6),(0,0))
        if p.get('il'):ilus(fr)
        pega(fr,a);pega(fr,b,60*(1-ease((t-.1)/.3)),ease((t-.1)/.2))
        if not solo and not tip:
            v=antes+int(p['p']*ease((t-.25)/.5)+.5);d=ImageDraw.Draw(fr);fn=inter(54,'Bold');d.text((940,AL+60),plata(v),font=fn,fill=ROJO,anchor='ra');d.text((940-d.textlength(plata(v),font=fn)-14,AL+72),'Llevas',font=inter(38,'Medium'),fill=VINO,anchor='ra')
        return fr
    E.append((n,q))
def tip(s):
    global cuenta
    AL=1150;im=cubre(s['foto'],W,AL);fo=FONDOS[cuenta%3];cuenta+=1;a=capa();d=ImageDraw.Draw(a)
    d.ellipse((70,AL-70,210,AL+70),fill=ROJO);d.text((140,AL-2),s['n'],font=lora(84),fill='white',anchor='mm')
    y=texto(d,s['txt'],80,AL+100,ajusta(s['txt'],84,860,2),VINO,860,1.08);b=capa();texto(ImageDraw.Draw(b),s['sub'],80,y+14,inter(48,'Regular'),VINO,840,1.25);n=s.get('b',5)*B
    def q(t):
        fr=Image.new('RGB',(W,H),fo);fr.paste(zoom(im,W,AL,t/n),(0,0));pega(fr,a,40*(1-ease(t/.3)));pega(fr,b,24*(1-ease((t-.35)/.3)),ease((t-.35)/.25));return fr
    E.append((n,q))
def lista(s):
    it=s['items'];n=(len(it)+s.get('b',5))*B;base=capa();d=ImageDraw.Draw(base);y0=texto(d,s['titulo'],80,220,ajusta(s['titulo'],92,860,2),VINO,860,1.08)+84
    alto=min(150,(1580-y0)//len(it));cs=[]
    for i,x in enumerate(it):
        c=capa();d=ImageDraw.Draw(c);y=y0+i*alto;r=min(38,alto//2-10);d.ellipse((80,y,80+2*r,y+2*r),fill=ROJO);d.text((80+r,y+r-1),str(i+1),font=inter(40,'Bold'),fill='white',anchor='mm')
        f=inter(50,'SemiBold')
        while d.textlength(x,font=f)>800:f=inter(f.size-2,'SemiBold')
        d.text((80+2*r+28,y+r),x,font=f,fill=VINO,anchor='lm');cs.append(c)
    def q(t):
        fr=Image.new('RGB',(W,H),ROSA);pega(fr,base)
        for i,c in enumerate(cs):
            u=t-i*B
            if u>0:
                k=ease(u/.25);cc=c if k>=1 else c.copy()
                if k<1:cc.putalpha(cc.getchannel('A').point(lambda v:int(v*k)))
                fr.paste(cc,(int(-60*(1-k)),0),cc)
        return fr
    E.append((n,q))
def elige(s):
    ps=[P[i] for i in s['ids']];fs=s.get('fotos') or ['',''];h=H//2;ims=[cubre(fs[i] or p['f'][0],W,h) for i,p in enumerate(ps)];a=capa();d=ImageDraw.Draw(a)
    for i,p in enumerate(ps):
        y=(700 if i==0 else 1330);nom=p['n'].split(',')[0];f=ajusta(nom,58,560,1);w=max(d.textlength(nom,font=f),d.textlength(p['b'],font=inter(34,'Medium')))
        d.rounded_rectangle((60,y,60+w+72,y+160),34,fill=(255,255,255));d.text((96,y+24),p['b'],font=inter(34,'Medium'),fill=VINO2);d.text((96,y+66),nom,font=f,fill=VINO)
        t=plata(p['p']);f=inter(66,'Bold');tw=d.textlength(t,font=f);d.rounded_rectangle((60,y-104,60+tw+60,y-8),48,fill=ROJO);d.text((90,y-56),t,font=f,fill='white',anchor='lm')
        yn=250 if i==0 else H//2+120;d.ellipse((800,yn-80,960,yn+80),fill=VINO);d.text((880,yn-2),'AB'[i],font=lora(96),fill='white',anchor='mm')
    if any(p.get('il') for p in ps):pastilla(d,60,170,'Fotos ilustrativas',inter(34,'Medium'),(255,255,255),VINO,24,58)
    n=s.get('b',6)*B
    def q(t):
        k=ease(t/.3);fr=Image.new('RGB',(W,H),'white');u=zoom(ims[0],W,h-6,t/n);v=zoom(ims[1],W,h-6,t/n);fr.paste(u,(int(-W*(1-k)),0));fr.paste(v,(int(W*(1-k)),h+6))
        pega(fr,a,0,ease((t-.25)/.2))
        if t>.3:
            d=ImageDraw.Draw(fr);r=int(86*ease((t-.3)/.2));d.ellipse((W/2-r,h-r,W/2+r,h+r),fill='white')
            if r>60:d.text((W/2,h-2),'o',font=lora(110),fill=ROJO,anchor='mm')
        return fr
    E.append((n,q))
def adivina(s):
    p=P[s['id']];im=cubre(s.get('foto') or p['f'][0],W,H,1.08);v=Image.new('RGB',(W,H),(58,8,26));gr=np.clip((np.arange(H)-900)/500,0,1)*.88;m=Image.fromarray((np.repeat(gr[:,None],W,1)*255).astype('uint8'))
    a=capa();d=ImageDraw.Draw(a);d.text((W/2,1130),f"{p['b']}, {p['n'].split(',')[0]}",font=inter(48,'Medium'),fill='white',anchor='mm')
    r=capa();d=ImageDraw.Draw(r);f=inter(170,'ExtraBold');w=d.textlength(plata(p['p']),font=f);d.rounded_rectangle((W/2-w/2-60,1220,W/2+w/2+60,1460),120,fill=ROJO);d.text((W/2,1338),plata(p['p']),font=f,fill='white',anchor='mm')
    n=12*B
    def q(t):
        fr=zoom(im,W,H,t/n,.16);fr.paste(v,(0,0),m);pega(fr,a)
        if p.get('il'):ilus(fr)
        i=int(t/(2*B))
        if i<3:
            u=(t-i*2*B)/(2*B);d=ImageDraw.Draw(fr);d.text((W/2,1340),str(3-i),font=inter(int(300-70*ease(u*2)),'ExtraBold'),fill='white',anchor='mm')
        else:pega(fr,r,50*(1-ease((t-6*B)/.25)),ease((t-6*B)/.15))
        return fr
    E.append((n,q))
def tonos(s):
    im=Image.open(f'{T}/img/boca.jpg').convert('RGB');AL=1290;m=Image.open(f'{T}/img/boca-mascara.png').getchannel('A').resize(im.size,Image.BICUBIC)
    a=np.asarray(im,float);k=np.asarray(m,float)[...,None]/255;Y=a@[.299,.587,.114];me=(Y*k[...,0]).sum()/k.sum();e=AL*1.12/im.height
    def tinte(hx):
        c=np.array([int(hx[i:i+2],16) for i in(1,3,5)],float);r=Y/me;o=c[None,None]*np.clip(.28+.72*r,0,1.45)[...,None];sp=np.clip((Y-185)/70,0,1)[...,None]*.75;o=o*(1-sp)+a*sp
        z=Image.fromarray(np.clip(a*(1-k)+o*k,0,255).astype('uint8'));z=z.resize((round(z.width*e),round(z.height*e)),Image.LANCZOS);return z.crop((0,0,round(W*1.12),z.height))
    for i,(nom,hx) in enumerate(s['tonos']):
        z=tinte(hx);n=s.get('b',3)*B;c=tuple(int(hx[j:j+2],16) for j in(1,3,5))
        def q(t,z=z,nom=nom,c=c,i=i,n=n):
            fr=Image.new('RGB',(W,H),CLARO);fr.paste(zoom(z,W,AL,1-ease(t/.35),.09),(0,0));d=ImageDraw.Draw(fr)
            r=int(74*(.7+.3*ease(t/.2)));d.ellipse((150-r,1390-r,150+r,1390+r),fill=c);d.text((258,1388),nom,font=lora(104),fill=VINO,anchor='lm')
            N=len(s['tonos'])
            for j in range(N):d.rounded_rectangle((80+j*96,1500,160+j*96,1512),6,fill=ROJO if j<=i else (235,197,197))
            return fr
        E.append((n,q))
def total(s):
    tz=trazo.resize((1000,int(trazo.height*1000/trazo.width)),Image.LANCZOS).rotate(6,expand=True,resample=Image.BICUBIC);a=capa();d=ImageDraw.Draw(a);d.text((W/2,560),s.get('txt',f'{cuenta} productos'),font=lora(92),fill=VINO,anchor='ma');d.text((W/2,1300),'más el envío a tu ciudad',font=inter(48,'Medium'),fill=VINO,anchor='ma');v=llevas
    b=capa();ImageDraw.Draw(b).text((W/2,960),plata(v),font=inter(190,'ExtraBold'),fill='white',anchor='mm')
    def q(t):
        fr=Image.new('RGB',(W,H),ROSA);w=max(1,int(tz.width*ease(t/.35)));c=tz.crop((0,0,w,tz.height));fr.paste(c,((W-tz.width)//2,960-tz.height//2),c);pega(fr,a);pega(fr,b,0,ease((t-.2)/.2));return fr
    E.append((s.get('b',4)*B,q))
def cierre(s):
    tz=trazo.resize((760,int(trazo.height*760/trazo.width)),Image.LANCZOS);a=capa();a.paste(tz,((W-760)//2,430),tz);d=ImageDraw.Draw(a);d.text((W/2-20,430+tz.height/2),'Arrebol',font=lora(150),fill='white',anchor='mm')
    y=texto(d,s['txt'],W/2,870,ajusta(s['txt'],82,820,3),VINO,820,1.15,'ma');b=capa();d=ImageDraw.Draw(b);t0='arrebol-maquillaje.netlify.app';f=inter(50);w=d.textlength(t0,font=f)
    d.rounded_rectangle((W/2-w/2-46,y+50,W/2+w/2+46,y+160),55,fill=VINO);d.text((W/2,y+105),t0,font=f,fill='white',anchor='mm');d.text((W/2,y+200),s.get('pie','Tienda de Medellín'),font=inter(46,'Medium'),fill=VINO2,anchor='ma')
    def q(t):
        fr=Image.new('RGB',(W,H),CLARO);pega(fr,a,30*(1-ease(t/.35)),max(.3,ease(t/.3)));pega(fr,b,30*(1-ease((t-.35)/.3)),ease((t-.35)/.25));return fr
    E.append((s.get('b',6)*B,q))
for s in g['escenas']:globals()[s['t']](s)
if '--cuadros' in sys.argv:
    d=sys.argv[sys.argv.index('--cuadros')+1];shutil.rmtree(d,ignore_errors=True);os.makedirs(d)
    for i,(n,q) in enumerate(E):q(n*.92).save(f'{d}/{i:02}.png')
    sys.exit()
def musica(dur,sem):
    sr=44100;n=int(dur*sr);x=np.zeros(n);r=np.random.default_rng(sem);tt=lambda d:np.arange(int(d*sr))/sr
    def pon(t,s,v):
        i=int(t*sr)
        if i<n:m=min(len(s),n-i);x[i:i+m]+=s[:m]*v
    k=tt(.28);bom=np.sin(2*np.pi*(48*k+9*(1-np.exp(-k*28))))*np.exp(-k*13);c=tt(.16);pal=np.diff(r.normal(size=len(c)),prepend=0)*np.exp(-c*26);h=tt(.05);pla=np.diff(r.normal(size=len(h)),prepend=0)*np.exp(-h*90)
    ac=[[[0,4,7,11],[-3,0,4,7],[5,9,12,16],[7,11,14,17]],[[0,3,7,10],[-4,0,3,7],[3,7,10,14],[-2,2,5,9]],[[0,4,7,14],[5,9,12,16],[-3,0,4,7],[5,9,12,16]],[[0,3,7,12],[5,8,12,15],[-2,2,5,10],[3,7,10,15]]][sem%4];raiz=220*2**([0,2,-2,3,-4][sem%5]/12);dem=sem%3
    nota=lambda f,d,a:(np.sin(2*np.pi*f*tt(d))+.35*np.sin(4*np.pi*f*tt(d))+.12*np.sin(6*np.pi*f*tt(d)))*np.exp(-tt(d)*a)
    pat=r.random((4,4))<.72
    for j in range(int(dur/B)+1):
        t=j*B;ch=ac[(j//4)%4]
        if dem==1:
            # aire de reguetón
            pon(t,bom,.72);pon(t+.75*B,pal,.13)
            if j%2:pon(t+.5*B,pal,.2)
        else:
            pon(t,bom,.75)
            if j%2:pon(t,pal,.2)
        pon(t+B/2,pla,.16);pon(t+B/4,pla,.07)
        if dem==2:pon(t+.75*B,pla,.1)
        pon(t+(B/2 if dem!=1 else 0),nota(raiz/4*2**(ch[0]/12),B*.5,5),.4)
        for m in range(4):
            if pat[j%4][m]:pon(t+m*B/4,nota(raiz*2*2**(ch[(j+m*(1+dem))%4]/12),.35,9),.13)
    f=int(.5*sr);x[-f:]*=np.linspace(1,0,f);x=np.tanh(x*1.1);x=x/np.abs(x).max()*.8
    return (np.repeat(x[:,None],2,1)*32767).astype('<i2')
tmp=tempfile.mkdtemp();cor=[0]
for n,_ in E:cor.append(cor[-1]+n)
N=round(cor[-1]*FPS);w=wave.open(tmp+'/m.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(44100);w.writeframes(musica(N/FPS,g.get('semilla',1)).tobytes());w.close()
ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',tmp+'/m.wav','-c:v','libx264','-crf',os.environ.get('CRF','25'),'-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',tmp+'/v.mp4'],stdin=subprocess.PIPE)
i=0
for k in range(N):
    t=k/FPS
    while i<len(E)-1 and t>=cor[i+1]-1e-6:i+=1
    ff.stdin.write(E[i][1](t-cor[i]).tobytes())
ff.stdin.close();assert ff.wait()==0;shutil.move(tmp+'/v.mp4',out);print(out,round(N/FPS,1),'s',plata(llevas) if llevas else '')
