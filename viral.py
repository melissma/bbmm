#!/usr/bin/env python3
"""Reels de Arrebol por escenas (1080x1920, 30 fps, cortes al ritmo, música propia).
Uso: python3 viral.py guion.json salida.mp4 [--cuadros carpeta]
Escenas de la campaña (tienda, chat, ruta, puerta, abre, emocion): ver historia.py. Objetos sobre la mesa: mesa.py. Guiones: campana.py.
guion: {"bpm":120,"semilla":1,"escenas":[...]}  Escenas:
 {"t":"gancho","foto":"f-liner","txt":"..."}
 {"t":"producto","id":"rr-blush","paso":"1","tip":"...","solo":1,"foto":"opcional"}   (solo: sin contador)
 {"t":"tip","foto":"...","n":"1","txt":"...","sub":"..."}
 {"t":"lista","titulo":"...","items":["..."]}
 {"t":"elige","ids":["a","b"],"fotos":["",""]}
 {"t":"adivina","id":"..."}
 {"t":"tonos","tonos":[["Rojo","#B3121F"]]}
 {"t":"real","tomas":[["r-labial",[.5,.2,.8],[.5,.17,.5],3]],"txt":"gancho","id":"producto","suma":1,"cuenta":1,"num":"1"}
   (fotos macro reales con cámara de comercial, ver real.py: [foto, inicio, fin, tiempos]. "num" pone un número grande)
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
rutaf=lambda f:f'{A}/fotos/{f}.jpg' if f[:2] in('f-','r-') else f'{A}/img/{f}.jpg' if f.startswith('n-') else f'{T}/img/{f}.jpg'
def cubre(f,w,h,z=1.12):
    im=Image.open(rutaf(f)).convert('RGB');k=max(w/im.width,h/im.height)*z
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
import mesa as MS,real as RL
from mesa import Obj,cae,sacude,suave
import cv2
E=[];llevas=0;cuenta=0;FX=[];compras=[];SEM=g.get('semilla',1);RR=np.random.default_rng(SEM);_ms={}
ini=lambda:sum(e[0] for e in E)
def fx(t,n,v=1.):FX.append((ini()+t,n,v))
CLAROS=['lino','marmol','madera','lino_rosa','saten_vino','madera_clara','saten_rosa'];SUP=g.get('mesa') or CLAROS[SEM%7];SUP2=g.get('mesa2') or CLAROS[(SEM+3)%7]
abref=lambda f:Image.open(rutaf(f)).convert('RGB')
pil=lambda a:Image.fromarray(a)
def mejor(f):  # las fotos pequeñas de la tienda no aguantan pantalla completa: se cambian por una grande del mismo tema
    return {'i-swatch-labio':'r-trazos','i-labio-brillo':'r-labios','i-lapiz-labio':'f-liner','i-compacto':'f-borla','i-polvo':'r-polvos','i-mascara-uso':'r-mascara','i-mascara':'r-mascara','i-pestana':'r-pestana','i-gloss':'r-gloss','i-rubor-coral':'r-mezcla','i-rubor-polvo':'r-coral','i-delineador':'f-ojo','i-esponja':'f-borla','i-iluminador':'r-mezcla','i-cal-brochas':'r-brochas'}.get(f,f if f[:2] in('f-','r-') else 'f-rosado')
CAM={'f-artista':([.5,.42,.98],[.40,.36,.72]),'f-boca':([.5,.4,.98],[.42,.33,.72]),'f-borla':([.5,.46,.98],[.5,.42,.74]),'f-cara':([.5,.42,.98],[.55,.36,.70]),'f-carro':([.5,.45,.98],[.55,.42,.72]),'f-espejo':([.5,.45,.98],[.58,.42,.72]),'f-liner':([.5,.45,.98],[.5,.42,.70]),'f-ojo':([.5,.46,.98],[.55,.48,.66]),'f-polvos':([.5,.5,.98],[.45,.45,.66]),'f-rizos':([.5,.44,.98],[.45,.38,.70]),'f-rosado':([.5,.5,.98],[.45,.45,.70]),
 'r-trazos':([.5,.60,.72],[.55,.58,.5]),'r-labios':([.5,.42,.9],[.6,.36,.6]),'r-polvos':([.5,.5,.95],[.36,.58,.55]),'r-mascara':([.5,.45,.95],[.52,.42,.62]),'r-pestana':([.5,.42,.95],[.42,.40,.66]),'r-gloss':([.48,.42,.95],[.46,.34,.62]),'r-mezcla':([.5,.45,.9],[.62,.5,.58]),'r-coral':([.5,.45,.98],[.5,.38,.62]),'r-brochas':([.5,.5,.95],[.6,.45,.65]),'r-sombra':([.5,.46,.95],[.5,.42,.6]),'r-brocha':([.55,.4,.95],[.55,.36,.74]),'r-rojo':([.45,.3,.9],[.5,.5,.6]),'r-gota':([.42,.4,.8],[.42,.38,.5]),'r-labial':([.5,.4,.95],[.5,.28,.62]),'r-naranja':([.55,.45,.8],[.46,.5,.55]),'r-morado':([.68,.44,.78],[.72,.42,.52]),'r-amarillo':([.66,.24,.62],[.72,.14,.44])}
vino=np.float32([46,6,20])
def sombra(fr,ini_y,fin_y,f):  # sombra vino solo detrás del texto
    z=np.clip((np.arange(H)-ini_y)/(fin_y-ini_y),0,1);z=(z*z*(3-2*z)*f).astype(np.float32)[:,None,None];return fr.astype(np.float32)*(1-z)+vino*z
def sobre(fr,o,k={}):  # pone un objeto real (etiqueta, sello) delante del video
    MS._pon(fr,o,o.mat(k.get('x'),k.get('y'),k.get('ang'),k.get('esc')),k.get('som',.9),k.get('alt',2.2),k.get('a',1.))
def rotulo(txt,y1,mx=126,an=880,n=5,x=78,arriba=False,trz=True):
    """texto del gancho: la última línea va sobre un trazo de labial de verdad que se pinta solo"""
    f=ajusta(txt,mx,an,n);ls=lineas(txt,f,an);p=int(f.size*1.13);y0=y1 if arriba else y1-len(ls)*p;c=capa();d=ImageDraw.Draw(c)
    som_=Image.new('L',(W,H),0);ds=ImageDraw.Draw(som_)
    for i,l in enumerate(ls):ds.text((x+3,y0+i*p+5),l,font=f,fill=150)
    som_=som_.filter(__import__('PIL.ImageFilter',fromlist=['x']).GaussianBlur(9));c.paste((30,4,14,255),(0,0),som_);d=ImageDraw.Draw(c)
    for i,l in enumerate(ls):d.text((x,y0+i*p),l,font=f,fill='white')
    tz=None
    if trz and len(ls)>1:
        w=int(_d.textlength(ls[-1],font=f))+150;im=MS.trazo(None,w).resize((w,int(f.size*1.62)),Image.LANCZOS);tz=Obj(im,x-70,y0+(len(ls)-1)*p-int(f.size*.17),piv=(0,0));tz.im=im
    ca=np.asarray(c).astype(np.float32);al=ca[...,3:]/255;ca=ca[...,:3]*al
    def pon(fr,t,a=1.,t0=.10):
        if a<=0:return fr
        u=1 if t0<0 else (t-t0)/.42
        if tz is not None and u>0:
            fr=np.clip(fr,0,255).astype(np.uint8)
            if u<1:q=Obj(pil(MS.pinta(tz.im,suave(u),SEM)),tz.x,tz.y,piv=(0,0))
            else:q=tz
            sobre(fr,q,dict(som=.5,alt=.5,a=a))
        return fr.astype(np.float32)*(1-al*a)+ca*a
    return pon,y0,tz is not None
def ilu(fr,t='Foto ilustrativa'):
    f=pil(np.clip(fr,0,255).astype(np.uint8));d=ImageDraw.Draw(f,'RGBA');fn=inter(29,'Medium');w=d.textlength(t,font=fn);d.rounded_rectangle((58,196,58+w+40,244),24,fill=(255,255,255,205));d.text((78,220),t,font=fn,fill=VINO,anchor='lm');return f
def gancho(s):
    f=mejor(s['foto']);a,b=CAM.get(f,([.5,.45,.95],[.5,.42,.7]));n=s.get('b',4)*B;mo=s.get('modo') or ['toma','revista','celular'][SEM%3];i0=ini()
    if mo=='revista':
        m=MS.Mesa(1500,2300,SUP2,SEM+2);rv=MS.revista(abref(f),s['txt'],sem=SEM);ob=Obj(rv,750,1130,-2.2+SEM%5,1);m.fija(Obj(MS.atrezo('labial',230),1230,1830,18,1),1,1.2);m.fija(ob,1,1.4);fx(.02,'papel',.8);fx(n*.5,'brocha',.3)
        def q(t):u=t/n;e=suave(u*.9+.1);return pil(m.cuadro(t+1,(750,1130+30*e,.93+.15*e+.02*ease(t/.2),1.5-2*e)))
    elif mo=='celular':
        m=MS.Mesa(1500,2500,SUP2,SEM+2);ma,scr=MS.telefono();ph,pw=ma.height,ma.width;pon,_,_=rotulo(s['txt'],1560,118,800,5,x=130);A_=np.asarray(ma);mk=np.asarray(scr);m.fija(Obj(MS.atrezo('polvo' if SEM%2 else 'naranja',620),1180,2020,20,1),.4);fx(.0,'toque',.9);fx(n-.30,'aire',1)
        def q(t):
            u=t/n;v=RL.toma(f,a,b,u,t+.3,SEM%2);v=sombra(v,640,1500,.80);v=np.clip(pon(v,t),0,255).astype(np.uint8);z=cv2.resize(v[:,33:-33],(pw,ph),interpolation=cv2.INTER_AREA);im=A_.copy();w_=(mk/255.)[...,None];im[...,:3]=np.clip(im[...,:3]*(1-w_)+np.minimum(z*1.03+3,255)*w_,0,255);e=suave(u);z2=max(0,(t-(n-.3))/.3);return pil(m.cuadro(t+1,(750,1220-20*e,.93+.05*e+.30*z2**2,2.2-2*e),[(Obj(im,750,1210,-2,1),dict(alt=1.6))]))
    else:
        pon,_,tz=rotulo(s['txt'],1500)
        if tz:fx(.12,'trazo',.8)
        fx(0,'aire',.5)
        def q(t):fr=RL.toma(f,a,b,t/n,t+.3,SEM%2);return pil(np.clip(pon(sombra(fr,600,1480,.78),t),0,255).astype(np.uint8))
    E.append((n,q))
ATZ={'labios':['labial','naranja'],'mejillas':['polvo','brocha'],'rostro':['polvo','brochas'],'ojos':['rizador','brochas'],'brochas':['brochas','polvo']}
def _estaciones(k,n):
    """una sola mesa donde se van acomodando las cosas; k = tipo de escena"""
    if k in _ms:return _ms[k]
    fil_=(n+1)//2;X=1010;Y=1420;pos=[(560,960)] if n==1 else [((560 if (j%2==0)==(i%2==0) else 560+X) if not(i==n-1 and n%2) else 560+X/2,960+Y*(i//2)) for i in range(n) for j in [i//2]]
    if n>1:pos=[(560+X*((i%2) if (i//2)%2==0 else 1-(i%2)) if not(i==n-1 and n%2) else 560+X/2,960+Y*(i//2)) for i in range(n)]
    m=MS.Mesa(1120 if n==1 else 1120+X,(1920 if n==1 else 500+Y*fil_),SUP,SEM);_ms[k]=[m,pos,0,[]];return _ms[k]
def _pasa(prev,cam,t,d=.30):
    """barrido de cámara de una cosa a la siguiente"""
    if prev is None:u=ease(t/.5);return (cam[0],cam[1],cam[2]*(1.12-.12*u),cam[3]),None
    if t>=d:return cam,None
    u=suave(t/d);v=6*(t/d)*(1-t/d)/d/30;c=tuple(p+(q-p)*u for p,q in zip(prev,cam));return (c[0],c[1],cam[2]*(1-.10*sin_(u)),c[3]),((cam[0]-prev[0])*v*.55,(cam[1]-prev[1])*v*.55)
sin_=lambda u:float(np.sin(np.pi*u))
def _escena_mesa(k,n,vivos,b,al_final=None):
    M=_estaciones(k,n);m,pos,i,_=M;cx,cy=pos[i];prev=(*pos[i-1],1.04,-1.) if i else None;M[2]+=1;dur=b*B;g1=(1.2,-1.0)[i%2];obs=vivos(cx,cy)
    if i:fx(0,'aire',.9)
    for o,t0,sn,vv in obs:
        if sn:fx(t0+(.24 if sn!='trazo' else 0),sn,vv)
    hecho=[False]
    def q(t):
        cam,mv=_pasa(prev,(cx,cy,1+.045*min(t/dur,1),g1*(1-.5*t/dur)),t);sh=sum(sacude(t,t0+.27) for o,t0,sn,_ in obs if sn=='foto');cam=(cam[0]+sh,cam[1]+sh*.6,cam[2],cam[3])
        if not hecho[0]:hecho[0]=True;[m.fija(o,1,o.alto) for o in M[3]];M[3]=[o for o,*_ in obs]
        V=[z for z in (cae(o,t,t0) if not hasattr(o,'mueve') else o.mueve(t) for o,t0,_,_ in obs) if z]
        return m.cuadro(t+i*3,cam,V,mueve=mv)
    return dur,q
def _pend(o,t0,am=16):  # etiqueta que cae y queda meciéndose de su cordel
    a0=o.ang
    def mv(t):
        r=cae(o,t,t0,.22,0,-90)
        if r:x=max(t-t0,0);r[1]['ang']=a0+am*np.exp(-x*3.1)*np.cos(x*8.5);r[1]['alt']+=.8*np.exp(-x*2)
        return r
    o.mueve=mv;return o
def producto(s):
    global llevas,cuenta
    p=P[s['id']];antes=llevas;llevas+=p['p'];compras.append((p['b'],p['n'].split(',')[0],p['p']));cuenta+=1;tot=sum(x['t']=='producto' for x in g['escenas']);b=s.get('b',4);solo=s.get('solo') or tot==1;f=s.get('foto') or p['f'][0];r=RR
    nm=p['n'].split(',')[0]
    def viv(cx,cy):
        m=_ms['producto'][0];at=ATZ.get(p['c'],['polvo'])[cuenta%2];wa={'labial':200,'naranja':560,'polvo':620,'brochas':620,'brocha':600,'rizador':430}[at];m.fija(Obj(MS.atrezo(at,wa),cx+300,cy+640,float(r.uniform(-14,22)),1),.5 if at!='labial' else 1,1.1)
        o=[(Obj(MS.foto(abref(f),770,880,28,None,cuenta),cx+float(r.uniform(-14,14)),cy-300,float(r.uniform(1.2,3.2))*(-1)**cuenta),.10 if tot>1 else .0,'foto',1)]
        if s.get('paso'):o.append((Obj(MS.sello(s['paso'],d=170),cx-350,cy-690,-8,1,None,1.4),.42,'sello',.8))
        et,pv=MS.etiqueta(plata(p['p']),p['b'] if not s.get('tip') else f"{p['b']}, {nm}",s.get('tip') or nm,w=600);o.append((_pend(Obj(et,cx-120+(70 if solo else 0),cy+95,float(r.uniform(-3,3)),1,pv,1.7),.34),.34,'etiqueta',1))
        if antes and tot>1 and not s.get('paso'):o.append((Obj(MS.tarjeta([('Llevas',inter(34,'SemiBold'),VINO2,1),(plata(llevas),inter(54,'ExtraBold'),VINO,1)],270,26,(255,226,222),5),cx+372,cy+250,6,1,None,1.3),.62,'papel',.7))
        return o
    n=max(1,tot);E.append(_escena_mesa('producto',n,viv,b))
    if p.get('il'):d0,q0=E[-1];E[-1]=(d0,lambda t,q0=q0:ilu(q0(t)))
def tip(s):
    global cuenta
    cuenta+=1;n=sum(x['t']=='tip' for x in g['escenas'])
    def viv(cx,cy):
        m=_ms['tip'][0];m.fija(Obj(MS.atrezo(['brochas','polvo','labial'][cuenta%3],[620,620,200][cuenta%3]),cx+300,cy+660,12,1),.5,1.1)
        return [(Obj(MS.foto(abref(s['foto']),770,880,28,None,cuenta),cx,cy-300,2.4*(-1)**cuenta),.08,'foto',1),(Obj(MS.sello(s['n'],d=180),cx-345,cy-690,-7,1,None,1.4),.36,'sello',.8),(Obj(MS.tarjeta([(s['txt'],ajusta(s['txt'],74,760,2),VINO,2),(s['sub'],inter(44,'Medium'),VINO2,3)],880,48),cx,cy+330,-1.6*(-1)**cuenta,1,None,1.3),.50,'papel',1)]
    E.append(_escena_mesa('tip',n,viv,s.get('b',5)))
def lista(s):
    it=s['items'];n=(len(it)+s.get('b',5))*B;m=MS.Mesa(1400,2200,SUP,SEM);f=ajusta(s['titulo'],78,720,2);ls=lineas(s['titulo'],f,720);al=128;h=150+len(ls)*int(f.size*1.14)+70+len(it)*al+70;w=900;p=MS.papel(w,h,(253,250,243),6,SEM);d=ImageDraw.Draw(p);y=92
    for l in ls:d.text((86,y),l,font=f,fill=VINO);y+=int(f.size*1.14)
    y+=52;d.line((86,y-24,w-86,y-24),fill=(222,186,184,255),width=3);cj=[]
    for x in it:
        d.rounded_rectangle((86,y+24,150,y+88),10,outline=(*VINO,255),width=5);fi=inter(50,'SemiBold')
        while d.textlength(x,font=fi)>w-290:fi=inter(fi.size-2,'SemiBold')
        d.text((186,y+56),x,font=fi,fill=VINO,anchor='lm');d.line((86,y+al-6,w-86,y+al-6),fill=(236,214,210,255),width=2);cj.append(y+56);y+=al
    d.rounded_rectangle((w/2-110,-20,w/2+110,54),14,fill=(196,156,96,255));d.rounded_rectangle((w/2-100,2,w/2+100,16),7,fill=(232,204,152,255));cx,cy=700,1040;X0,Y0=cx-w/2,cy-h/2;m.fija(Obj(MS.atrezo('labial',210),1130,1790,24,1),1,1.2);m.fija(Obj(MS.atrezo('polvo',560),230,1840,0,1),.4);m.fija(Obj(p,cx,cy,0,1),1,1.2);ch=[]
    for i,c in enumerate(cj):  # chulos hechos con labial
        k=np.zeros((130,150),np.uint8);r=np.random.default_rng(SEM+i);P0=np.array([[24,66],[56,104],[128,18]],np.int32);cv2.polylines(k,[P0+r.integers(-4,5,(3,2)).astype(np.int32)],False,255,15,cv2.LINE_AA);k=cv2.GaussianBlur(k,(0,0),1);tx=MS.ruido(130,150,5,r,2)*70;im=np.dstack([np.clip(v+tx,0,255) for v in ROJO]+[k*np.clip(1+tx/90,.6,1)]).astype(np.uint8);ch.append(im);fx(1.2*B+i*B,'lapiz',1)
    fx(.0,'papel',.8);l0=[1.2*B+i*B for i in range(len(it))]
    def q(t):
        V=[]
        for i,im in enumerate(ch):
            u=(t-l0[i])/.22
            if u>0:
                k=im.copy();k[...,3]=(k[...,3]*np.clip((u*170-np.arange(150))/12,0,1)[None]).astype(np.uint8);V.append((Obj(k,X0+130,Y0+cj[i]-6),dict(som=0)))
        u=t/n;return pil(m.cuadro(t,(cx+8*(u-.5),cy+30-20*u,1.0+.05*ease(u*1.4)+.05*(1-ease(t/.4)),-1.2+1.6*u),V))
    E.append((n,q))
def elige(s):
    global cuenta
    ps=[P[i] for i in s['ids']];fs=s.get('fotos') or ['',''];tot=sum(x['t']=='elige' for x in g['escenas']);b=s.get('b',6);cuenta+=1
    if 'elige' not in _ms:_ms['elige']=[MS.Mesa(1300,560+1760*tot,SUP,SEM),[(650,1080+1760*i) for i in range(tot)],0,[]]
    def lev(o,t0,ta):  # se levanta cuando le toca, como cuando uno la coge
        def mv(t):
            r=cae(o,t,t0)
            if r:u=np.clip(1-abs((t-ta)/(.95*B)),0,1);u=u*u*(3-2*u);r[1]['esc']*=1+.055*u;r[1]['alt']+=3.2*u;r[1]['ang']+=(-1.4 if o.x<650 else 1.4)*u
            return r
        o.mueve=mv;return o
    def viv(cx,cy):
        o=[]
        for i,p in enumerate(ps):
            q=-1 if i==0 else 1;x,y=cx+q*150,cy-60+q*352;o.append((lev(Obj(MS.foto(abref(fs[i] or p['f'][0]),640,560,24,None,i+cuenta),x,y,q*1.8),.06+.2*i,(2.4+2*i)*B),.06+.2*i,'foto',1))
        for i,p in enumerate(ps):
            q=-1 if i==0 else 1;x,y=cx+q*150,cy-60+q*352;et,pv=MS.etiqueta(plata(p['p']),p['b'],p['n'].split(',')[0],w=430,s=86);o.append((_pend(Obj(et,cx-q*255,y-40,float(-q*3),1,pv,1.8),.42+.16*i),.42+.16*i,'etiqueta',.8));o.append((Obj(MS.sello('AB'[i],d=150,c=VINO),cx+q*400,(cy-150 if i==0 else cy+545),q*8,1,None,1.4),.30+.2*i,'sello',.8))
        return o
    E.append(_escena_mesa('elige',tot,viv,b))
    if any(p.get('il') for p in ps):d0,q0=E[-1];E[-1]=(d0,lambda t,q0=q0:ilu(q0(t),'Fotos ilustrativas'))
def _raspa(p,f):
    """raspadita de verdad: se raspa la capa plateada y sale el precio"""
    n=12*B;m=MS.Mesa(1300,2200,SUP,SEM);r=np.random.default_rng(SEM);cx,cy=650,1080;w,h=800,330;ca=MS.tarjeta([(' ',inter(20),VINO,1)],w+80,10,sem=7);ca=MS.papel(w+80,h+170,(253,240,236),16,7);d=ImageDraw.Draw(ca);no=p['n'].split(',')[0];fn=ajusta(f"{p['b']}, {no}",46,w-20,1);d.text(((w+80)/2,32),f"{p['b']}, {no}",font=fn,fill=VINO,anchor='ma');base=np.asarray(ca).copy();pr=Image.fromarray(base);fp=inter(190,'ExtraBold');ImageDraw.Draw(pr).text(((w+80)/2,110+h/2),plata(p['p']),font=fp,fill=ROJO,anchor='mm');pr=np.asarray(pr).astype(np.float32)
    v=.72+MS.ruido(h,w,3,r,2)*.28+MS.ruido(h,w,240,r,2)*.42;pl=np.float32([206,204,212])*v[...,None];pi=Image.fromarray(np.clip(pl,0,255).astype(np.uint8));dd=ImageDraw.Draw(pi)
    for i in range(-2,12):
        for j in range(5):dd.text((i*170+(j%2)*85,j*78+4),'$',font=lora(56),fill=(164,160,172))
    pl=np.asarray(pi).astype(np.float32);pts=[];N=9
    for j in range(N+1):pts.append((36+(w-72)*j/N,(34 if j%2 else h-34)+r.uniform(-14,14)))
    pts=np.array(pts);mig=[(float(r.uniform(.05,.95)),r.normal(0,1,2)*[70,34]+[0,60],int(r.integers(3,9)),float(r.uniform(.55,.95))) for _ in range(70)]
    m.fija(Obj(MS.atrezo('labial',200),1100,1920,16,1),1,1.2);fo=Obj(MS.foto(abref(f),770,740,28,None,3),cx,cy-350,-2);m.fija(fo,1,1);ini_r,fin_r=4.3*B,6*B
    fx(0,'papel',.8);[fx(j*2*B,'sello',.9) for j in range(3)];fx(ini_r,'raspa',fin_r-ini_r)
    def q(t):
        k=np.zeros((h,w),np.uint8);u=np.clip((t-ini_r)/(fin_r-ini_r),0,1)
        if u>0:
            L=u*N;j=int(L);L2=[tuple(map(int,z)) for z in pts[:j+1]]
            if j<N:z=pts[j]+(pts[j+1]-pts[j])*(L-j);L2.append(tuple(map(int,z)))
            cv2.polylines(k,[np.array(L2,np.int32)],False,255,104,cv2.LINE_AA)
            if u>=1:k=np.maximum(k,int(255*ease((t-fin_r)/.12)))
        mk=(k.astype(np.float32)/255*(1+0))[...,None];im=pr.copy();z=im[110:110+h,40:40+w,:3];im[110:110+h,40:40+w,:3]=z*mk+pl*(1-mk);im=np.clip(im,0,255).astype(np.uint8);V=[(Obj(im,cx,cy+285,1.2,1+.05*np.exp(-max(t-fin_r,0)*6)*(t>fin_r)),dict(alt=1.4))]
        if u>0:
            c=np.zeros((h+260,w+200,4),np.uint8)
            for a,dv,rr,gg in mig:
                if u>a:x0=np.interp(a*N,range(N+1),pts[:,0]);y0=np.interp(a*N,range(N+1),pts[:,1]);e=ease((u-a)*3);cv2.ellipse(c,(int(x0+100+dv[0]*e),int(y0+dv[1]*e+40)),(rr,max(2,rr//2)),dv[0]*4,0,360,(int(196*gg),int(194*gg),int(204*gg),255),-1,cv2.LINE_AA)
            V.append((Obj(c,cx,cy+110+195+90),dict(som=.7,alt=.3)))
        j=int(t/(2*B))
        if t<fin_r-.02:x=t-j*2*B;V.append((Obj(MS.sello(str(3-min(j,2)),d=250),cx+300,cy-650,8,1+.35*np.exp(-x*16)),dict(alt=1.6)))
        uu=t/n;return ilu(m.cuadro(t,(cx+sacude(t,fin_r,14),cy-40+60*suave(t/fin_r),1+.05*suave(t/fin_r)+.03*ease((t-fin_r)/.3),-1+uu),V))
    return n,q
def _numero(fr,t,j,u,y=1385):
    f=pil(np.clip(fr,0,255).astype(np.uint8));d=ImageDraw.Draw(f);d.text((W/2+5,y+8),str(3-j),font=inter(int(300-70*ease(u*2)),'ExtraBold'),fill=(60,8,26),anchor='mm');d.text((W/2,y),str(3-j),font=inter(int(300-70*ease(u*2)),'ExtraBold'),fill='white',anchor='mm');return np.asarray(f).copy()
def _precio(p,y=1360,nombre=True):
    et,pv=MS.etiqueta(plata(p['p']),p['b'] if nombre else '',p['n'].split(',')[0] if nombre else '',w=640,lado='izq',s=140 if nombre else 170);return Obj(et,-165,y,-3,1,pv,2.2)
def _entra(fr,o,t,t0):
    u=t-t0
    if u>0:e=1-np.exp(-u*11)*np.cos(u*9);sobre(fr,o,dict(x=o.x-760*(1-e),ang=o.ang+13*np.exp(-u*3.2)*np.cos(u*8),alt=2.4))
    return fr
def _luz(fr,t,fin):  # cuarto oscuro y una linterna que busca
    if t>=fin+.12:return fr
    x=W*(.5+.30*np.sin(t*2.3+SEM));y=H*(.40+.17*np.sin(t*3.1+1+SEM));R=np.hypot(MS.xx-x,(MS.yy-y)*.94);l=.05+1.12*np.clip(1-(R/330)**3.2,0,1)+.20*np.exp(-(R/520)**2);l=l.astype(np.float32)
    if t>=fin:l=np.maximum(l,(t-fin)/.12*(1 if int(t*60)%3 else .6))
    return fr.astype(np.float32)*cv2.merge((l,l*.985,l*.93))
def adivina(s):
    p=P[s['id']];f0=s.get('foto') or p['f'][0];mo=s.get('modo') or 'raspa'
    if mo=='raspa':E.append(_raspa(p,f0));return
    f=mejor(f0);a,b=CAM[f];n=12*B;o=_precio(p,1370,True);fin=6*B;fx(fin+.02,'interruptor' if mo=='linterna' else 'etiqueta',1);fx(fin+.05,'etiqueta',.8)
    def q(t):
        if mo=='linterna':fr=RL.toma(f,a,b,t/n,t+.3,0);fr=sombra(fr,1000,1700,.45);fr=_luz(fr,t,fin)
        else:  # misterio: arranca pegado a la textura y se va alejando
            j=min(int(t/(2*B)),3);ws=[.13,.24,.46,a[2]];w1=ws[j];u=min((t-j*2*B)/(2*B),1);c=[b[0]+(a[0]-b[0])*j/3,b[1]+(a[1]-b[1])*j/3];fr=RL.toma(f,[*c,w1],[*c,w1*(1.10 if j<3 else .86)],u,(t-j*2*B),0);fr=sombra(fr,900,1700,.5)
        if t<fin:
            j=int(t/(2*B));fr=_numero(fr,t,j,(t-j*2*B)/(2*B))
        else:fr=_entra(np.clip(fr,0,255).astype(np.uint8).copy(),o,t,fin)
        return ilu(fr) if p.get('il') else pil(np.clip(fr,0,255).astype(np.uint8))
    E.append((n,q))
def tonos(s):
    im=Image.open(f'{T}/img/boca.jpg').convert('RGB');m_=Image.open(f'{T}/img/boca-mascara.png').getchannel('A').resize(im.size,Image.BICUBIC);a=np.asarray(im,float);k=np.asarray(m_,float)[...,None]/255;Y=a@[.299,.587,.114];me=(Y*k[...,0]).sum()/k.sum();N=len(s['tonos']);b=s.get('b',3)*B;n=N*b
    def tinte(hx):c=np.array([int(hx[i:i+2],16) for i in(1,3,5)],float);r=Y/me;o=c[None,None]*np.clip(.28+.72*r,0,1.45)[...,None];sp=np.clip((Y-185)/70,0,1)[...,None]*.75;o=o*(1-sp)+a*sp;return Image.fromarray(np.clip(a*(1-k)+o*k,0,255).astype('uint8'))
    ph=[np.asarray(MS.foto(tinte(h),880,690,26,None,2)) for _,h in s['tonos']];m=MS.Mesa(1400,2200,SUP,SEM);cx,cy=700,1060;al=min(150,600//N);pa=MS.papel(930,al*N+90,(253,251,247),8,SEM);d=ImageDraw.Draw(pa)
    m.fija(Obj(MS.atrezo('labial',190),1180,1900,20,1),1,1.2);m.fija(Obj(pa,cx,cy+330,.6,1),1,1.2);tz=[]
    for i,(nom,h) in enumerate(s['tonos']):
        t_=MS.trazo(h,470,0,['rojo','nude','fucsia','durazno'][i%4]).resize((470,int(al*.86)),Image.LANCZOS);c=Image.new('RGBA',(400,al),(0,0,0,0));ImageDraw.Draw(c).text((0,al/2-4),nom,font=ajusta(nom,66,390,1),fill=VINO,anchor='lm');y=cy+330-(N-1)*al/2+i*al;tz.append((t_,c,y));fx(i*b+.05,'trazo',1)
    def q(t):
        i=min(int(t/b),N-1);x=t-i*b;u=min(x/.28,1);f=ph[i] if i==0 or u>=1 else cv2.addWeighted(ph[i-1],1-u,ph[i],u,0);V=[(Obj(f,cx,cy-370,-1.6),{})]
        for j in range(i+1):
            t_,c,y=tz[j];z=suave((t-j*b-.04)/.4)
            if z>0:V.append((Obj(MS.pinta(t_,z,j),cx-190,y),dict(som=.35,alt=.3)))
            if t-j*b>.3:V.append((Obj(c,cx+260,y),dict(som=0,a=ease((t-j*b-.3)/.2))))
        u=t/n;return pil(m.cuadro(t,(cx,cy-20+20*u,1.0+.05*u,.8-1.4*u),V))
    E.append((n,q))
def real(s):
    global llevas,cuenta
    TT=s['tomas'];n=sum(x[3] for x in TT)*B;ac=[0]
    for x in TT:ac.append(ac[-1]+x[3]*B)
    for x in ac[:-1]:fx(x,'aire',.8)
    p=P[s['id']] if s.get('id') else None;prim=not E;bajo=bool(s.get('txt')) and not p and TT[0][0]=='r-labial';pon=None;mo=s.get('modo') or ('linterna' if s.get('cuenta') and SEM%2 else '')
    if s.get('txt'):pon,_,tz=rotulo(s['txt'],1500 if bajo else 268,116,900,3,70,not bajo)
    if s.get('txt') and tz and not s.get('cuenta'):fx(.12,'trazo',.8)
    sale=s.get('sale',.12);ob=ll=None;fin=6*B
    if s.get('num'):ob=Obj(MS.sello(s['num'],d=230),180,1340,-8,1,None,1.6);fx(.05,'sello',1);fnm=ajusta(s.get('nom',' '),92,680,1)
    elif s.get('cuenta'):ob=_precio(p,1370);fx(fin+.02,'interruptor' if mo=='linterna' else 'etiqueta',1);fx(fin+.06,'etiqueta',.8)
    elif p:
        antes=llevas;llevas+=p['p'];compras.append((p['b'],p['n'].split(',')[0],p['p']));cuenta+=1;ob=_precio(p,1350);fx(sale*n,'etiqueta',1)
        if s.get('suma') and antes:ll=Obj(MS.tarjeta([('Llevas',inter(34,'SemiBold'),VINO2,1),(plata(llevas),inter(54,'ExtraBold'),VINO,1)],280,26,(255,226,222),5),790,1070,6,1,None,1.8);fx(sale*n+.3,'papel',.6)
    eti='Fotos ilustrativas' if len({x[0] for x in TT})>1 else 'Foto ilustrativa'
    def q(t):
        i=0
        while i<len(TT)-1 and t>=ac[i+1]-1e-6:i+=1
        x=TT[i];tl=t-ac[i];fr=RL.toma(x[0],x[1],x[2],tl/(ac[i+1]-ac[i]),tl+(.3 if prim and i==0 and mo=='linterna' else 0),i)
        if s.get('txt') and not bajo:z=(np.clip(1-np.arange(H)/860,0,1)**1.3*.62).astype(np.float32)[:,None,None];fr=fr*(1-z)+vino*z
        if bajo or s.get('num') or s.get('cuenta'):fr=sombra(fr,900,1560,.66)
        if s.get('cuenta'):
            if mo=='linterna':fr=_luz(fr,t,fin)
            if t<fin:
                fr=pon(fr,t,1.,-1);j=int(t/(2*B));fr=_numero(fr,t,j,(t-j*2*B)/(2*B))
            else:fr=_entra(np.clip(fr,0,255).astype(np.uint8).copy(),ob,t,fin)
            return ilu(fr,eti)
        if pon:fr=pon(fr,t)
        fr=np.clip(fr,0,255).astype(np.uint8).copy()
        if s.get('num'):
            z=max(t-.02,0);sobre(fr,ob,dict(esc=1+.5*np.exp(-z*15),a=min(1,z*20)));f=pil(fr);ImageDraw.Draw(f).text((323,1346),s.get('nom',''),font=fnm,fill=(40,4,16),anchor='lm');ImageDraw.Draw(f).text((320,1340),s.get('nom',''),font=fnm,fill='white',anchor='lm');fr=np.asarray(f).copy()
        elif p:
            _entra(fr,ob,t,sale*n);u=t-sale*n-.3
            if ll and u>0:sobre(fr,ll,dict(esc=1+.45*np.exp(-u*14),a=min(1,u*12)))
        return ilu(fr,eti)
    E.append((n,q))
def total(s):
    n=s.get('b',4)*B;M=_ms.get('producto');re_,_=MS.recibo(s.get('txt',f'{cuenta} productos'),[(c,b_,plata(v)) for b_,c,v in compras],plata(llevas))
    if M:m,pos=M[0],M[1];xs=[x for x,_ in pos];ys=[y for _,y in pos];cx,cy=(min(xs)+max(xs))/2,(min(ys)+max(ys))/2-60;e=min(1080/(max(xs)-min(xs)+930),1700/(max(ys)-min(ys)+1250),.86);prev=(*pos[-1],1.04,0)
    else:m=MS.Mesa(1300,2200,SUP,SEM);cx,cy,e,prev=650,1080,1,None;m.fija(Obj(MS.atrezo('naranja',640),1010,1830,8,1),.4);m.fija(Obj(MS.atrezo('labial',200),200,1850,-14,1),1,1.2)
    es=min(1.0 if M else 1.16,1230/re_.height)/e;ob=Obj(re_,cx,cy-20/e,-2.2,es,None,2.2);k=np.zeros((210,470),np.uint8);th=np.linspace(-2.4,4.3,60);el=np.stack([235+np.cos(th)*(208+th*3),105+np.sin(th)*(78+th*2)],1).astype(np.int32);y0=(re_.height-210-re_.height/2)*es;fx(0,'foto',1.1);fx(.05,'papel',1);fx(.9*B,'lapiz',1.1);h=[0]
    def q(t):
        if M and not h[0]:h[0]=1;[m.fija(o,1,o.alto) for o in M[3]];M[3]=[]
        u=ease(t/.34);c=(prev[0]+(cx-prev[0])*u,prev[1]+(cy-prev[1])*u,prev[2]+(e-prev[2])*u,1.5*u) if prev else (cx,cy,e*(1.08-.08*u),1.);c=(c[0]+sacude(t,.18,12)/e,c[1],c[2]*(1+.05*t/n),c[3]-2*t/n);V=[z for z in(cae(ob,t,-.08,.26,7),) if z];v=(t-.9*B)/.3
        if v>0:
            kk=k.copy();cv2.polylines(kk,[el[:max(2,int(60*min(v,1)))]],False,255,11,cv2.LINE_AA);im=np.dstack([np.full_like(kk,z) for z in ROJO]+[(kk*.88).astype(np.uint8)]);r=2.2*np.pi/180;dx,dy=150*es,y0;V.append((Obj(im,ob.x+dx*np.cos(-r)-dy*np.sin(-r),ob.y+dx*np.sin(-r)+dy*np.cos(-r),-2.2,es),dict(som=0)))
        return pil(m.cuadro(t+20,c,V))
    E.append((n,q))
def cierre(s):
    n=s.get('b',6)*B;m=MS.Mesa(1300,2200,SUP2,SEM+9);cx,cy=650,1060;w=880;f=ajusta(s['txt'],74,w-130,3);ls=lineas(s['txt'],f,w-130);h=360+len(ls)*int(f.size*1.16)+300;p=MS.papel(w,h,(253,249,243),10,SEM);d=ImageDraw.Draw(p);y=350
    for l in ls:d.text((w/2,y),l,font=f,fill=VINO,anchor='ma');y+=int(f.size*1.16)
    y+=44;t0='arrebol-maquillaje.netlify.app';fu=inter(47);wu=d.textlength(t0,font=fu);d.rounded_rectangle((w/2-wu/2-34,y,w/2+wu/2+34,y+100),50,fill=(*VINO,255));d.text((w/2,y+50),t0,font=fu,fill='white',anchor='mm');d.text((w/2,y+132),s.get('pie','Tienda de Medellín'),font=inter(42,'Medium'),fill=VINO2,anchor='ma')
    at=[('naranja',600,1080,1780,6),('polvo',640,240,300,0),('labial',215,175,1760,-16),('brochas',640,1090,330,0)];i=SEM%4;j=(i+1+SEM%2)%4
    for q_ in {i,j,2}:a_,wa,x_,y_,g_=at[q_];m.fija(Obj(MS.atrezo(a_,wa),x_,y_,g_,1),1 if a_=='labial' else .45,1.2)
    tz=MS.trazo(None,720);ImageDraw.Draw(tz).text((tz.width/2-14,tz.height/2-6),'Arrebol',font=lora(140),fill='white',anchor='mm');tz=np.asarray(tz);ob=Obj(p,cx,cy,-1.4,1,None,1.3);fx(0,'papel',1);fx(.2,'trazo',1)
    def q(t):
        r=cae(ob,t,-.14,.30,5,-30);V=[r] if r else [];z=suave((t-.14)/.42)
        if z>0:V.append((Obj(MS.pinta(tz,z,3),cx-4,cy-h/2+195,-3.4),dict(som=.4,alt=.35)))
        u=t/n;return pil(m.cuadro(t+5,(cx,cy+10,1.0+.055*u+.06*(1-ease(t/.4)),1.4-1.8*u),V))
    E.append((n,q))
exec(compile(open(A+'/historia.py',encoding='utf8').read(),A+'/historia.py','exec'))
INI=[]
for s in g['escenas']:INI.append(ini());globals()[s['t']](s)
if '--cuadros' in sys.argv:
    d=sys.argv[sys.argv.index('--cuadros')+1];shutil.rmtree(d,ignore_errors=True);os.makedirs(d)
    if '--en' in sys.argv:  # --en 2:.5,3:.9  cuadros a tamaño real
        for z in sys.argv[sys.argv.index('--en')+1].split(','):i,u=z.split(':');E[int(i)][1](E[int(i)][0]*float(u)).save(f'{d}/{i}_{u}.jpg',quality=90)
        sys.exit()
    tira=[]
    for i,(n,q) in enumerate(E):
        for u in((.0,.12,.45,.93) if n>1.2 else (.05,.9)):tira.append(q(n*u).resize((270,480),Image.LANCZOS))
    c=12;o=Image.new('RGB',(270*c,480*((len(tira)-1)//c+1)),'white');[o.paste(x,(i%c*270,i//c*480)) for i,x in enumerate(tira)];o.save(f'{d}/tira.jpg',quality=88)
    sys.exit()
tmp=tempfile.mkdtemp();cor=[0]
for n,_ in E:cor.append(cor[-1]+n)
def eventos():
    # qué pasa en cada segundo, para que la música lo acompañe (ver musica.py)
    ev=[];S=g['escenas'];tot=any(s['t'] in('total','puerta','abre') for s in S);prim=True
    for i,s in enumerate(S):
        t0=INI[i];k=s['t'];dur_=(INI+[cor[-1]])[i+1]-t0
        if i:ev.append((t0,'corte'))
        if k=='real':
            q=t0
            for x in s['tomas'][:-1]:q+=x[3]*B;ev.append((q,'corte'))
        if k=='adivina' or s.get('cuenta'):ev+=[(t0+j*2*B,'tic') for j in range(3)];ev.append((t0+6*B,'golpe'))
        elif k=='puerta':ev.append((t0+.80,'golpe'))
        elif k=='abre' and not any(x['t']=='puerta' for x in S):ev.append((t0+.32*s.get('b',6)*B,'golpe'))
        elif k=='total':ev.append((t0,'golpe'))
        elif k=='cierre':ev.append((t0,'cierre'))
        elif k in('real','producto','uno') and s.get('id'):
            t1=t0+s.get('sale',.12)*dur_ if k=='real' else t0
            if not tot and prim and t0>0:ev.append((t0,'golpe'))
            ev.append((t1,'caja'));prim=False
        elif i==1 and not tot and not any(x['t']=='adivina' or x.get('cuenta') for x in S):ev.append((t0,'golpe'));prim=False
    return ev
def musica(dur):
    import musica as MU
    sem=g.get('semilla',1);e=g.get('musica') or MU.ESTILOS[sem%7];print('música:',e);return MU.hacer(dur,B,e,sem//4,eventos(),FX)
N=round(cor[-1]*FPS);w=wave.open(tmp+'/m.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(44100);w.writeframes(musica(N/FPS).tobytes());w.close()
if '--solo-musica' in sys.argv:  # cambia el sonido de un video ya hecho, sin volver a dibujarlo
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',out,'-i',tmp+'/m.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',tmp+'/v.mp4'],check=True);shutil.move(tmp+'/v.mp4',out);print(out,round(N/FPS,1),'s');sys.exit()
ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',tmp+'/m.wav','-c:v','libx264','-crf',os.environ.get('CRF','25'),'-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',tmp+'/v.mp4'],stdin=subprocess.PIPE)
i=0
for k in range(N):
    t=k/FPS
    while i<len(E)-1 and t>=cor[i+1]-1e-6:i+=1
    ff.stdin.write(E[i][1](t-cor[i]).tobytes())
ff.stdin.close();assert ff.wait()==0;shutil.move(tmp+'/v.mp4',out);print(out,round(N/FPS,1),'s',plata(llevas) if llevas else '')
