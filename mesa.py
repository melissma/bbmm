"""Mesa de verdad: fotos impresas, etiquetas, recibos, tarjetas y trazos de labial sobre lino, satén, mármol o madera,
con luz de ventana que se mueve, sombras de contacto, cámara en mano, enfoque y grano. La usa viral.py.
Mesa(ancho,alto,superficie,semilla) -> m.fija(obj) deja algo quieto; m.cuadro(t,cam,vivos) -> cuadro 1080x1920 RGB.
obj = Obj(imagen RGBA, x, y, ang, esc, pivote, alto) en coordenadas de la mesa. cam = (x, y, escala, giro)."""
import os,numpy as np,cv2
from math import sin,cos,pi,exp
from PIL import Image,ImageDraw,ImageFont,ImageFilter
A=os.path.dirname(os.path.abspath(__file__));T=os.environ.get('TIENDA','/home/claude/arrebol-maquillaje');W,H=1080,1920
VINO,VINO2,ROJO,HUESO=(74,14,34),(122,68,82),(196,18,42),(250,246,240)
def lora(s,it=False):
    f=ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/Lora-'+('Italic-' if it else '')+'Variable.ttf',s);f.set_variation_by_axes([700 if not it else 600]);return f
inter=lambda s,w='SemiBold':ImageFont.truetype(f'/usr/share/fonts/opentype/inter/InterDisplay-{w}.otf',s)
mono=lambda s,b=True:ImageFont.truetype(f"/usr/share/fonts/truetype/liberation/LiberationMono-{'Bold' if b else 'Regular'}.ttf",s)
ease=lambda t:1-(1-min(max(t,0),1))**3
suave=lambda x:(lambda x:x*x*(3-2*x))(min(max(x,0),1))
_d=ImageDraw.Draw(Image.new('RGB',(9,9)))
def lineas(t,f,w):
    r=[];l=''
    for p in t.split():
        n=(l+' '+p).strip()
        if _d.textlength(n,font=f)>w and l:r.append(l);l=p
        else:l=n
    return r+[l]
def ajusta(t,mx,w,n,fu=lora):
    s=mx
    while (len(lineas(t,fu(s),w))>n or max(_d.textlength(l,font=fu(s)) for l in lineas(t,fu(s),w))>w) and s>30:s-=2
    return fu(s)
# ───────── superficies ─────────
def ruido(h,w,paso,r,oc=4):
    o=np.zeros((h,w),np.float32);a=1;s=0
    for k in range(oc):
        p=max(paso/2**k,1.2);g=r.random((int(h/p)+3,int(w/p)+3)).astype(np.float32);o+=a*cv2.resize(g,(w,h),interpolation=cv2.INTER_CUBIC);s+=a;a*=.5
    return o/s-.5
TELAS={'lino':(232,221,206),'lino_rosa':(228,196,190),'saten_rosa':(222,164,164),'saten_vino':(120,22,44),'saten_perla':(226,208,192),'marmol':(238,234,231),'madera':(156,108,74),'madera_clara':(206,170,130),'papel_rosa':(240,205,203),'papel_lila':(208,198,232)}
def superficie(nom,h,w,sem):
    r=np.random.default_rng(sem);c=np.float32(TELAS[nom]);e=2 if nom.startswith('saten') or nom=='marmol' else 1;h0,w0=h,w;h,w=h//e+1,w//e+1
    if nom.startswith('lino'):
        def hilo(a,b,p):
            g=r.normal(0,1,(int(a/p)+2,int(b/46)+3)).astype(np.float32);return cv2.resize(g,(b,a),interpolation=cv2.INTER_CUBIC)
        y,x=np.mgrid[0:h,0:w].astype(np.float32);ho=hilo(h,w,4.2);ve=hilo(w,h,4.2).T
        tr=np.sin(y*pi/2.1)*np.sin(x*pi/2.1);v=.030*ho+.030*ve+.045*tr+.03*(np.abs(np.sin(y*pi/4.2))+np.abs(np.sin(x*pi/4.2))-1.2)
        f=ruido(h,w,900,r,2);f=cv2.GaussianBlur(f,(0,0),40);v+=np.clip(cv2.Sobel(f,cv2.CV_32F,1,1,ksize=5)*90,-.10,.10)+f*.10;I=c*(1+v[...,None])
    elif nom.startswith('saten'):
        y,x=np.mgrid[0:h,0:w].astype(np.float32);n1=ruido(h,w,620,r,2);n2=ruido(h,w,420,r,2);an=r.uniform(.5,1.0);u=(x*np.float32(cos(an))+y*np.float32(sin(an)))/205+n1*5.2+n2*1.5
        s=np.sin(u);v=.5+.5*s;pl=np.sin(u*2.3+n2*5)*.07;b0=.50 if nom=='saten_vino' else .74;I=c*(b0+(1.06-b0)*v+pl)[...,None]+np.float32([255,240,232])*(np.clip(v+pl,0,1)**9*(.34 if nom=='saten_vino' else .15))[...,None]
        I*=(1+cv2.resize(r.normal(0,.012,(h//2,w)).astype(np.float32),(w,h)))[...,None]
    elif nom=='marmol':
        n=ruido(h,w,700,r,5);y,x=np.mgrid[0:h,0:w].astype(np.float32);ds=ruido(h,w,420,r,5)*620;q=cv2.remap(ruido(h,w,520,r,4),x+ds,y+ds*.6,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
        mo=np.clip(ruido(h,w,300,r,3)*5+.35,0,1);ve=cv2.GaussianBlur((np.exp(-(np.abs(q)/.016))*.26+np.exp(-(np.abs(q)/.09))*.10)*mo,(0,0),1.6);I=c*(1+n*.10)[...,None]-np.float32([190,196,192])*ve[...,None]
    elif nom.startswith('madera'):
        y,x=np.mgrid[0:h,0:w].astype(np.float32);b=cv2.resize(r.random((h//260+3,w//22+3)).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC);fi=cv2.resize(r.normal(0,1,(h//70+2,w)).astype(np.float32),(w,h),interpolation=cv2.INTER_LINEAR)
        q=ruido(h,w,1500,r,2)*3+x/210;v=.045*np.sin(q*7)+.26*(b-.5)+.055*fi;v-=.30*np.exp(-np.abs(((x+60)%430)-215)/2.2);I=c*(1+v)[...,None]*np.float32([1,.985,.96])
    else:I=c*(1+ruido(h,w,3,r,2)*.07+ruido(h,w,900,r,2)*.08)[...,None]
    I=np.clip(I,0,255).astype(np.uint8)
    if e>1:I=cv2.resize(I,(w0,h0),interpolation=cv2.INTER_CUBIC);I=np.clip(I.astype(np.int16)+r.normal(0,2.4,(h0,w0,1)).astype(np.int16),0,255).astype(np.uint8)
    return I
def ventana(h,w,sem):
    """luz: 1 = sol, 0 = sombra. Marcos de ventana y hojas, fuera de foco."""
    r=np.random.default_rng(sem+5);Lz=np.zeros((h,w),np.float32);an=r.uniform(-.42,-.22);es=w/330
    def pt(x,y):return [int((x*cos(an)-y*sin(an)+w*.5)*8),int((x*sin(an)*.6+y*cos(an)+h*.5)*8)]
    pw,ph=118*es,170*es;t=sem%3
    if t==2:  # persiana
        for k in range(-40,40):
            y=k*46*es;cv2.fillPoly(Lz,[np.array([pt(-w,y),pt(w,y),pt(w,y+27*es),pt(-w,y+27*es)],np.int32)],1.,cv2.LINE_AA,3)
    else:
        for i in range(-9,9):
            for j in range(-14,14):
                if (i//3+j//4)%2 and w>400:pass
                x,y=i*(pw+15*es),j*(ph+15*es);cv2.fillPoly(Lz,[np.array([pt(x,y),pt(x+pw,y),pt(x+pw,y+ph),pt(x,y+ph)],np.int32)],1.,cv2.LINE_AA,3)
    Lz=cv2.GaussianBlur(Lz,(0,0),5*es);Ho=np.zeros((h,w),np.float32)
    if t!=2:
        for _ in range(max(2,int(h*w/(330*420*es*es)))):
            x,y=r.uniform(0,w),r.uniform(0,h);a=r.uniform(0,6.28)
            for k in range(11):
                x+=cos(a)*21*es;y+=sin(a)*21*es;a+=r.uniform(-.12,.16)
                for l in(-1,1):b=a+l*.95;L=(38-abs(k-4)*3)*es;cv2.ellipse(Ho,(int(x+cos(b)*L*.55),int(y+sin(b)*L*.55)),(max(2,int(L*.6)),max(1,int(L*.17))),b*57.3,0,360,1.,-1,cv2.LINE_AA)
        Ho=cv2.GaussianBlur(Ho,(0,0),2.6*es)
    return Lz,Ho
_gr=[cv2.resize(np.random.default_rng(i).normal(0,2.7,(H//2,W//2)).astype(np.float32),(W,H),interpolation=cv2.INTER_LINEAR) for i in range(7)];_gr=[cv2.merge((x,x,x)) for x in _gr]
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);_v=1-.17*np.clip(((xx/W-.5)**2*1.5+(yy/H-.5)**2)*2.1,0,1);_v=cv2.merge((_v,_v,_v));_fo=np.clip((np.abs(yy/H-.47)-.33)/.17,0,1)**1.4;_fo=cv2.merge((_fo,_fo,_fo))
class Obj:
    def __init__(s,im,x,y,ang=0,esc=1,piv=None,alto=1.,multi=False):
        a=np.asarray(im.convert('RGBA') if isinstance(im,Image.Image) else im);s.h,s.w=a.shape[:2];s.al=a[...,3].copy();s.pre=cv2.merge([cv2.multiply(a[...,i],s.al,scale=1/255) for i in range(3)]+[s.al])
        s.x,s.y,s.ang,s.esc,s.piv,s.alto,s.multi=x,y,ang,esc,piv or (s.w/2,s.h/2),alto,multi;s.da=1.
    def mat(s,x=None,y=None,ang=None,esc=None):
        x=s.x if x is None else x;y=s.y if y is None else y;a=(s.ang if ang is None else ang)*pi/180;e=s.esc if esc is None else esc;c,q=cos(a)*e,sin(a)*e;px,py=s.piv
        return np.array([[c,-q,x-c*px+q*py],[q,c,y-q*px-c*py],[0,0,1]],np.float64)
def _pon(dst,o,M,som=1.,alt=1.,a=1.,sx=10,sy=16,e=1.):
    """pega el objeto con su sombra. alt: qué tan levantado está de la mesa."""
    h,w=dst.shape[:2];c=cv2.perspectiveTransform(np.float64([[[0,0],[o.w,0],[o.w,o.h],[0,o.h]]]),M)[0];m=int(30+70*alt*e);x0,y0=np.floor(c.min(0)-m).astype(int);x1,y1=np.ceil(c.max(0)+m+[sx*alt*e,sy*alt*e]).astype(int)
    x0,y0,x1,y1=max(x0,0),max(y0,0),min(x1,w),min(y1,h)
    if x1-x0<3 or y1-y0<3:return
    Q=np.array([[1,0,-x0],[0,1,-y0],[0,0,1.]])@M;sz=(int(x1-x0),int(y1-y0));P=cv2.warpPerspective(o.pre,Q,sz,flags=cv2.INTER_AREA if e<.6 else cv2.INTER_LINEAR);R=dst[y0:y1,x0:x1]
    if som>0:
        k=4;ss=(max(sz[0]//k,2),max(sz[1]//k,2));al=cv2.resize(P[...,3],ss,interpolation=cv2.INTER_AREA).astype(np.float32)/255
        def sh(dx,dy,b):N=np.float32([[1,0,dx/k],[0,1,dy/k]]);return cv2.GaussianBlur(cv2.warpAffine(al,N,ss),(0,0),max(b/k,.6))
        s=np.maximum(sh(2*e,3*e,4*e)*.34*max(0,1.6-alt),sh(sx*alt*e,sy*alt*e,(9+15*alt)*e)*.42/(.55+.45*alt));s=1-cv2.resize(s,sz,interpolation=cv2.INTER_LINEAR)*som*a;f=R.astype(np.float32);f*=cv2.merge((s,s,s*.4+.6*s))
    else:f=R.astype(np.float32)
    al=P[...,3].astype(np.float32)*(a/255)
    if o.multi:pr=P[...,:3].astype(np.float32);q=pr/255+(1-P[...,3:].astype(np.float32)/255);f=f*(1-a+a*q)
    else:f=f*(1-cv2.merge((al,al,al)))+P[...,:3].astype(np.float32)*a
    dst[y0:y1,x0:x1]=np.clip(f,0,255).astype(np.uint8)
class Mesa:
    def __init__(s,w,h,sup,sem=1):
        s.w,s.h,s.sem=w,h,sem;s.m=200;s.base=superficie(sup,h+2*s.m,w+2*s.m,sem);s.lz,s.ho=ventana((h+2*s.m)//4,(w+2*s.m)//4,sem);s.lu=1.
    def fija(s,o,som=1.,alt=1.):_pon(s.base,o,np.array([[1,0,s.m],[0,1,s.m],[0,0,1.]])@o.mat(),som,alt)
    def camara(s,t,cam,mano=1.):
        cx,cy,e,g=cam;k=s.sem;cx+=mano*(5*sin(t*1.7+k)+3*sin(t*3.9+k*2));cy+=mano*(6*sin(t*1.3+k*3)+2.5*sin(t*4.7));g=(g+mano*.22*sin(t*1.1+k))*pi/180;f=2600.
        tx=(5.5+.9*sin(t*.9+k))*pi/180;ty=1.6*sin(t*.7+k)*pi/180
        Rx=np.array([[1,0,0],[0,cos(tx),-sin(tx)],[0,sin(tx),cos(tx)]]);Ry=np.array([[cos(ty),0,sin(ty)],[0,1,0],[-sin(ty),0,cos(ty)]]);Rz=np.array([[cos(g),-sin(g),0],[sin(g),cos(g),0],[0,0,1]]);R=Rx@Ry@Rz
        G=np.column_stack((R[:,0],R[:,1],[0,0,f/e]))@np.array([[1,0,-cx],[0,1,-cy],[0,0,1.]]);return np.array([[f,0,W/2],[0,f,H/2],[0,0,1.]])@G
    def cuadro(s,t,cam,vivos=(),mano=1.,foco=1.,luz=None,mueve=None):
        """vivos: lista de (obj, {x,y,ang,esc,alt,a,som}). luz: función opcional (cuadro float)->cuadro. mueve: (dx,dy) desenfoque de barrido."""
        G=s.camara(t,cam,mano);e=cam[2];D=np.array([[1,0,-s.m],[0,1,-s.m],[0,0,1.]]);F=cv2.warpPerspective(s.base,G@D,(W,H),flags=cv2.INTER_AREA if e<.7 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
        for o,k in vivos:
            if k.get('a',1)>0:_pon(F,o,G@o.mat(k.get('x'),k.get('y'),k.get('ang'),k.get('esc')),k.get('som',1.),k.get('alt',o.alto),k.get('a',1.),e=e)
        S=np.diag([4.,4.,1.]);sw=np.array([[1,0,3.2*sin(t*.8+s.sem)],[0,1,2.2*sin(t*1.1)],[0,0,1.]]);Z=np.diag([.25,.25,1.])@G@D@S
        l=cv2.warpPerspective(s.lz,Z,(W//4,H//4),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT);q=cv2.warpPerspective(s.ho,Z@sw,(W//4,H//4),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT);l=l*(1-.75*q);l=cv2.resize(l,(W,H),interpolation=cv2.INTER_LINEAR)
        l=.62+(l-.62)*s.lu;F=F.astype(np.float32)*cv2.merge((.80+.29*l,.785+.275*l,.80+.215*l))
        if mueve and max(map(abs,mueve))>3:
            n=int(min(max(map(abs,mueve)),90))|1;K=np.zeros((n,n),np.float32);dx,dy=mueve;L=(dx*dx+dy*dy)**.5;cv2.line(K,(int(n/2-dx/L*n/2),int(n/2-dy/L*n/2)),(int(n/2+dx/L*n/2),int(n/2+dy/L*n/2)),1.);K/=K.sum();F=cv2.resize(cv2.filter2D(cv2.resize(F,(W//2,H//2)),-1,K),(W,H))
        elif foco:
            b=cv2.resize(cv2.GaussianBlur(cv2.resize(F,(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),2.3*foco),(W,H),interpolation=cv2.INTER_LINEAR);F=F*(1-_fo)+b*_fo
        if luz:F=luz(F)
        F=(F-128)*1.04+129;return np.clip(F*_v+_gr[int(t*30)%7],0,255).astype(np.uint8)
def cae(o,t,t0,d=.30,giro=9,dy=-60):
    """caída sobre la mesa: llega grande y levantado, y se asienta."""
    u=(t-t0)/d
    if u<=0:return None
    k=min(u,1)**2.2;re=0 if u<1 else exp(-(u-1)*5)*sin((u-1)*11)*.012
    return (o,dict(x=o.x,y=o.y+dy*(1-k),ang=o.ang+giro*(1-k),esc=o.esc*(1+.42*(1-k)+re),alt=o.alto+6.5*(1-k),a=min(1,u*3)))
sacude=lambda t,t0,f=9:f*exp(-(t-t0)*13)*sin((t-t0)*70) if t>t0 else 0
# ───────── objetos ─────────
def papel(w,h,c=HUESO,r=0,sem=1):
    g=np.random.default_rng(sem);v=1+ruido(h,w,2.4,g,2)*.045+ruido(h,w,max(w,h),g,2)*.05;a=np.clip(np.float32(c)*v[...,None],0,255).astype(np.uint8);im=Image.fromarray(a).convert('RGBA')
    if r:m=Image.new('L',(w*2,h*2),0);ImageDraw.Draw(m).rounded_rectangle((0,0,w*2-1,h*2-1),r*2,fill=255);im.putalpha(m.resize((w,h),Image.LANCZOS))
    return im
def brillo(im,f=.16,sem=0):
    """reflejo de papel fotográfico"""
    w,h=im.size;a=np.asarray(im.convert('RGBA')).astype(np.float32);y,x=np.mgrid[0:h,0:w].astype(np.float32);d=(x/w*.8+y/h*.6);p=.35+.3*((sem*37%10)/10);g=np.exp(-((d-p)/.13)**2)*f+np.exp(-((d-p-.24)/.035)**2)*f*.6+(1-y/h)*.05
    a[...,:3]=a[...,:3]*(1-g[...,None])+255*g[...,None];return Image.fromarray(a.astype(np.uint8))
def recorta(im,w,h,cy=.5):
    k=max(w/im.width,h/im.height);im=im.resize((round(im.width*k),round(im.height*k)),Image.LANCZOS);x=(im.width-w)//2;y=int((im.height-h)*cy);return im.crop((x,y,x+w,y+h))
def foto(im,w=880,h=1040,b=30,ba=None,sem=0,cy=.5):
    ba=b if ba is None else ba;p=papel(w+2*b,h+b+ba,(253,251,247),6,sem+3);i=recorta(im,w,h,cy).filter(ImageFilter.UnsharpMask(2,60,2));p.paste(brillo(i,.13,sem).convert('RGB'),(b,b));d=ImageDraw.Draw(p);d.rectangle((b,b,b+w-1,b+h-1),outline=(120,100,95,255));return p
def sello(t,c=ROJO,d=170):
    k=3;im=Image.new('RGBA',(d*k,d*k),(0,0,0,0));q=ImageDraw.Draw(im);q.ellipse((0,0,d*k-1,d*k-1),fill=c);im=im.resize((d,d),Image.LANCZOS);a=np.asarray(im).astype(np.float32).copy();y,x=np.mgrid[0:d,0:d].astype(np.float32);g=np.clip(1-np.hypot(x-d*.33,y-d*.28)/(d*.55),0,1)[...,None]**2*46;a[...,:3]=np.clip(a[...,:3]+g,0,255);im=Image.fromarray(a.astype(np.uint8));ImageDraw.Draw(im).text((d/2,d/2-2),t,font=lora(int(d*.60)),fill='white',anchor='mm');return im
def cordel(d,pts,w=5):
    for c,o,z in(((150,112,84,255),1,w+1),((214,184,150,255),0,w-1)):d.line([(x+o,y+o) for x,y in pts],fill=c,width=z,joint='curve')
def etiqueta(precio,arriba='',nombre='',w=560,h=None,c=(251,245,234),lado='arriba',s=132,sem=2):
    """etiqueta de cartón con ojal y cordel. Devuelve (imagen, pivote)"""
    f=inter(s,'ExtraBold');w=int(max(w,_d.textlength(precio,font=f)+150));fn=ajusta(nombre,58,w-110,2) if nombre else None;ln=lineas(nombre,fn,w-110) if nombre else [];h=h or int(96+s*1.02+(52 if arriba else 0)+len(ln)*(fn.size*1.12 if fn else 0)+(46 if nombre else 20));L=120;k=2
    m=Image.new('L',(w*k,h*k),0);q=ImageDraw.Draw(m);ch=66*k
    if lado=='arriba':q.polygon([(ch,0),(w*k-ch,0),(w*k,ch),(w*k,h*k),(0,h*k),(0,ch)],fill=255);oj=(w/2,40)
    else:q.polygon([(ch,0),(w*k,0),(w*k,h*k),(ch,h*k),(0,h*k-ch),(0,ch)],fill=255);oj=(40,h/2)
    q.ellipse(((oj[0]-13)*k,(oj[1]-13)*k,(oj[0]+13)*k,(oj[1]+13)*k),fill=0);p=papel(w,h,c,0,sem);p.putalpha(m.resize((w,h),Image.LANCZOS));d=ImageDraw.Draw(p);d.ellipse((oj[0]-24,oj[1]-24,oj[0]+24,oj[1]+24),outline=(176,140,92,255),width=9)
    cx=w/2+(26 if lado!='arriba' else 0);y=76 if lado=='arriba' else 44
    if arriba:d.text((cx,y),arriba,font=inter(38,'SemiBold'),fill=VINO2,anchor='ma');y+=50
    for l in ln:d.text((cx,y),l,font=fn,fill=VINO,anchor='ma');y+=int(fn.size*1.12)
    d.text((cx,y+(10 if nombre else 2)),precio,font=f,fill=ROJO,anchor='ma')
    if lado=='arriba':
        o=Image.new('RGBA',(w,h+L),(0,0,0,0));o.paste(p,(0,L));d=ImageDraw.Draw(o);x=w/2;cordel(d,[(x-4,L+38),(x-20,L-20),(x-22,L-74),(x,2)]);cordel(d,[(x+4,L+38),(x+19,L-26),(x+17,L-78),(x,2)]);return o,(w/2,0)
    L=330;o=Image.new('RGBA',(w+L,h),(0,0,0,0));o.paste(p,(L,0));d=ImageDraw.Draw(o);y=h/2;cordel(d,[(L+40,y-3),(L-60,y-26),(L-190,y-14),(0,y-34)]);cordel(d,[(L+40,y+4),(L-70,y+20),(L-200,y+4),(0,y+18)]);return o,(0,h/2)
def tarjeta(partes,w=820,pad=56,c=HUESO,sem=4,centro=True,r=8):
    """partes: [(texto, fuente, color, máx líneas)]"""
    ls=[(l,f,co) for t,f,co,_ in partes for l in lineas(t,f,w-2*pad)];h=int(2*pad+sum(f.size*1.2 for _,f,_ in ls));p=papel(w,h,c,r,sem);d=ImageDraw.Draw(p);y=pad
    for l,f,co in ls:d.text((w/2 if centro else pad,y),l,font=f,fill=co,anchor='ma' if centro else 'la');y+=int(f.size*1.2)
    return p
def recibo(titulo,filas,total,pie='más el envío a tu ciudad',w=760):
    f=mono(37,False);fb=mono(37);h=250+len(filas)*104+330;p=papel(w,h,(249,248,244),0,9);d=ImageDraw.Draw(p);d.text((w/2,56),'ARREBOL',font=mono(74),fill=(38,30,34),anchor='ma');d.text((w/2,142),titulo,font=f,fill=(60,50,54),anchor='ma');ra='- '*40
    raya=lambda y:d.text((44,y),(ra)[:int((w-88)/_d.textlength('-',font=f))],font=f,fill=(110,100,104));raya(190);y=240;cor=[]
    for n,m,v in filas:
        k=fb
        while _d.textlength(n,font=k)+_d.textlength(v,font=fb)>w-120:k=mono(k.size-1)
        d.text((44,y),n,font=k,fill=(38,30,34));d.text((w-44,y),v,font=fb,fill=(38,30,34),anchor='ra');d.text((44,y+44),m,font=mono(29,False),fill=(105,95,99));y+=104;cor.append(y)
    raya(y);d.text((44,y+62),'TOTAL',font=mono(58),fill=(38,30,34));d.text((w-44,y+44),total,font=mono(88),fill=ROJO,anchor='ra');d.text((w/2,y+176),pie,font=mono(34,False),fill=(60,50,54),anchor='ma');y+=260;h=y
    m=Image.new('L',(w,h),255);q=ImageDraw.Draw(m);z=19
    for x in range(0,w,z*2):q.polygon([(x,h),(x+z,h-15),(x+2*z,h)],fill=0);q.polygon([(x,0),(x+z,13),(x+2*z,0)],fill=0)
    p=p.crop((0,0,w,h));a=np.asarray(p).astype(np.float32).copy();x=np.arange(w,dtype=np.float32)/w;a[...,:3]*=(1-.10*np.abs(x-.5)**2*4+.02*np.sin(x*9))[None,:,None];p=Image.fromarray(np.clip(a,0,255).astype(np.uint8));p.putalpha(m);return p,cor
_tz=None
def trazo(color=None,w=1000,ang=0,cual='rojo'):
    """trazo de labial real (foto), teñido del color que se pida"""
    im=Image.open(f'{T}/img/trazo-{cual}.webp').convert('RGBA')
    if color:
        a=np.asarray(im).astype(np.float32).copy();m=a[...,3]>120;Y=a[...,:3]@np.float32([.35,.45,.2]);me=np.median(Y[m]);q=(Y/me)[...,None];c=np.float32([int(color[i:i+2],16) for i in(1,3,5)] if isinstance(color,str) else color);sp=np.clip((Y-me*1.25)/(255-me),0,1)[...,None];a[...,:3]=np.clip(c*np.clip(.35+.65*q,0,1.5)*(1-sp*.55)+255*sp*.55,0,255);im=Image.fromarray(a.astype(np.uint8))
    im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS);return im.rotate(ang,expand=True,resample=Image.BICUBIC) if ang else im
def pinta(im,u,sem=0):
    """el trazo aparece como si lo estuvieran pintando, de izquierda a derecha, con borde irregular"""
    a=np.asarray(im).copy()
    if u>=1:return a
    h,w=a.shape[:2];g=ruido(h,64,26,np.random.default_rng(sem),3).mean(1)*w*.5;x=np.arange(w)[None,:];lim=(u*1.12-.06)*w+g[:,None];a[...,3]=(a[...,3]*np.clip((lim-x)/14+.5,0,1)).astype(np.uint8);return a
_at={}
def atrezo(n,w):
    """cosas de verdad recortadas de fotos con fondo claro, para poner en la mesa"""
    if (n,w) in _at:return _at[n,w]
    if n=='labial':  # el labial rojo, recortado del fondo rojo por su contorno
        I=cv2.imread(f'{A}/fotos/r-labial.jpg');m=np.full(I.shape[:2],cv2.GC_BGD,np.uint8);h0,w0=m.shape;m[int(h0*.04):int(h0*.995),int(w0*.30):int(w0*.70)]=cv2.GC_PR_FGD;m[int(h0*.10):int(h0*.45),int(w0*.45):int(w0*.55)]=cv2.GC_FGD;m[int(h0*.55):int(h0*.98),int(w0*.38):int(w0*.62)]=cv2.GC_FGD;s=4;q=cv2.resize(I,(w0//s,h0//s),interpolation=cv2.INTER_AREA);mm=cv2.resize(m,(w0//s,h0//s),interpolation=cv2.INTER_NEAREST);cv2.grabCut(q,mm,None,np.zeros((1,65)),np.zeros((1,65)),4,cv2.GC_INIT_WITH_MASK);al=((mm==1)|(mm==3)).astype(np.uint8)*255;n_,lb,st,_=cv2.connectedComponentsWithStats(al);al=np.where(lb==1+np.argmax(st[1:,4]),255,0).astype(np.uint8);al=cv2.GaussianBlur(cv2.resize(al,(w0,h0),interpolation=cv2.INTER_CUBIC),(0,0),2.2);al=np.clip((al.astype(np.float32)-110)*2.2,0,255).astype(np.uint8);ys,xs=np.where(al>128);b=(slice(ys.min(),ys.max()+1),slice(xs.min(),xs.max()+1));im=Image.fromarray(np.dstack((I[...,::-1],al))[b])
    else:
        r={'barra':f'{T}/img/i-base-barra.jpg','frascos':f'{T}/img/i-polvo.jpg','naranja':f'{A}/fotos/r-naranja.jpg','polvo':f'{T}/img/i-bronce.jpg','brochas':f'{A}/img/n-brochas.jpg','brocha':f'{A}/img/n-brocha.jpg','rizador':f'{T}/img/i-rizador.jpg'}[n];I=np.asarray(Image.open(r).convert('RGB')).astype(np.float32)
        if n=='polvo':I=I[:int(I.shape[0]*.86)]
        if n=='rizador':I=I[:,int(I.shape[1]*.27):]
        fo=np.percentile(I.reshape(-1,3),88 if n!='naranja' else 95,axis=0);q=np.clip(I/fo*1.03,0,1);o=1-q.min(2);h,wi=o.shape;y,x=np.mgrid[0:h,0:wi].astype(np.float32);bo=np.clip(np.minimum(np.minimum(x,wi-x),np.minimum(y,h-y))/(wi*.05),0,1) if n in('polvo','frascos') else 1;al=np.clip((o-.05)/.22,0,1)*bo;im=Image.fromarray(np.dstack((I,al*255)).astype(np.uint8))
    im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS);_at[n,w]=im;return im
def revista(im,frase,w=1010,h=1500,sem=0,num=1):
    i=recorta(im,w,h,.4).filter(ImageFilter.UnsharpMask(2,50,2));a=np.asarray(i).astype(np.float32);y=np.arange(h,dtype=np.float32)/h;g=np.clip((y-.44)/.42,0,1)**1.2*.80;t=np.clip(1-y/.2,0,1)*.34;a=a*(1-(g+t)[:,None,None])+np.float32([46,6,20])*(g+t)[:,None,None];p=Image.fromarray(a.astype(np.uint8)).convert('RGBA');d=ImageDraw.Draw(p);f=lora(100)
    while _d.textlength('ARREBOL',font=f)<w-110:f=lora(f.size+4)
    d.text((w/2,34),'ARREBOL',font=f,fill='white',anchor='ma');d.text((58,34+f.size*1.22),'MAQUILLAJE',font=inter(30,'SemiBold'),fill='white');d.text((w-58,34+f.size*1.22),'MEDELLÍN',font=inter(30,'SemiBold'),fill='white',anchor='ra');q=ajusta(frase,118,w-190,5);ls=lineas(frase,q,w-190);yy0=h-110-len(ls)*q.size*1.08
    for l in ls:d.text((62,yy0),l,font=q,fill='white');yy0+=q.size*1.08
    a=np.asarray(brillo(p,.14,sem)).astype(np.float32).copy();x=np.arange(w,dtype=np.float32);a[...,:3]*=(1-.42*np.exp(-x/9)-.20*np.exp(-np.abs(x-34)/10))[None,:,None];o=Image.new('RGBA',(w+14,h+10),(0,0,0,0));d=ImageDraw.Draw(o)
    for k in range(7,0,-1):d.rectangle((k*2,k,w+k*2-1,h+k),fill=(236-(k%2)*34,)*3+(255,))
    o.paste(Image.fromarray(np.clip(a,0,255).astype(np.uint8)),(0,0));return o
def telefono(w=930,h=1760):
    """marco de celular con la pantalla transparente. Devuelve imagen y (x,y,w,h) de la pantalla"""
    k=2;b=26;o=Image.new('RGBA',(w*k,h*k),(0,0,0,0));d=ImageDraw.Draw(o);d.rounded_rectangle((0,0,w*k-1,h*k-1),118*k,fill=(150,140,138,255));d.rounded_rectangle((5*k,5*k,w*k-5*k,h*k-5*k),113*k,fill=(62,56,58,255));d.rounded_rectangle((9*k,9*k,w*k-9*k,h*k-9*k),109*k,fill=(12,10,12,255));m=Image.new('L',(w*k,h*k),0);ImageDraw.Draw(m).rounded_rectangle((b*k,b*k,(w-b)*k,(h-b)*k),92*k,fill=255);return o.resize((w,h),Image.LANCZOS),m.resize((w,h),Image.LANCZOS)

# ───────── paquete, caja y puerta ─────────
def carton(w,h,sem=1,c=(190,146,102)):
    r=np.random.default_rng(sem);y,x=np.mgrid[0:h,0:w].astype(np.float32);v=1+ruido(h,w,3,r,2)*.10+cv2.resize(r.normal(0,1,(h,w//30+2)).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC)*.018+np.sin(x*2*pi/11+ruido(h,w,200,r,2)*2)*.016+ruido(h,w,500,r,3)*.12
    k=r.random((h,w))>.9985;v-=cv2.GaussianBlur(k.astype(np.float32),(0,0),1.1)*1.1;return np.clip(np.float32(c)*v[...,None],0,255).astype(np.uint8)
def _barras(d,x,y,w,h,r):
    q=x
    while q<x+w:z=int(r.integers(2,8));d.rectangle((q,y,q+z,y+h),fill=(30,24,26));q+=z+int(r.integers(2,8))
def guia(ciudad='TU CASA',para='TI',w=430,h=300,sem=2):
    p=papel(w,h,(252,251,248),6,sem);d=ImageDraw.Draw(p);t=(30,24,26);d.text((24,20),'DE: ARREBOL, MEDELLÍN',font=inter(21,'SemiBold'),fill=t);d.line((24,52,w-24,52),fill=t,width=3);d.text((24,64),'PARA',font=inter(21,'Medium'),fill=t);d.text((24,88),para,font=ajusta(para,62,w-48,1,lambda s:inter(s,'ExtraBold')),fill=t);d.text((24,162),ciudad,font=ajusta(ciudad,50,w-48,1,lambda s:inter(s,'Bold')),fill=ROJO);_barras(d,24,232,w-48,46,np.random.default_rng(sem));return p
def paquete(w=820,h=620,ciudad='TU CASA',para='TI',sem=1):
    """caja de cartón cerrada vista desde arriba, con cinta, guía y el trazo de Arrebol"""
    al=74;I=np.zeros((h+al,w,4),np.uint8);c=carton(w,h+al,sem).astype(np.float32);c[h:]*=.62;y,x=np.mgrid[0:h+al,0:w].astype(np.float32);b=np.minimum(np.minimum(x,w-x),np.minimum(y,np.abs(h-y)));c*=(1-.16*np.exp(-b/5))[...,None];c[h-3:h+2]*=1.16;c[h//2-2:h//2+2]*=.55
    I[...,:3]=np.clip(c,0,255);I[...,3]=255;p=Image.fromarray(I);ci=Image.new('RGBA',(w,104),(214,176,120,150));p.alpha_composite(ci,(0,h//2-52));g=np.asarray(p).astype(np.float32).copy();yy_=np.arange(h//2-52,h//2+52);g[yy_,:,:3]+=(18*np.exp(-((yy_-h//2+22)/9.)**2))[:,None,None];p=Image.fromarray(np.clip(g,0,255).astype(np.uint8));gu=guia(ciudad,para,sem=sem).rotate(1.6,expand=True,resample=Image.BICUBIC);p.alpha_composite(gu,(w-gu.width-42,h//2-gu.height//2-70));t=trazo(None,300);ImageDraw.Draw(t).text((t.width/2-6,t.height/2-3),'Arrebol',font=lora(58),fill='white',anchor='mm');p.alpha_composite(t.rotate(-4,expand=True,resample=Image.BICUBIC),(36,h-t.height-58));return p
def tapete(w=1180,h=1000,sem=1,txt='HOLA',c=(146,106,68)):
    r=np.random.default_rng(sem);n=np.zeros((h,w),np.float32)
    for a in(-35,20,75):k=np.zeros((15,15),np.float32);cv2.line(k,(int(7-7*cos(a/57.3)),int(7-7*sin(a/57.3))),(int(7+7*cos(a/57.3)),int(7+7*sin(a/57.3))),1.);n=np.maximum(n,cv2.filter2D((r.random((h,w))>.93).astype(np.float32),-1,k/3)*r.uniform(.8,1))
    n=np.clip(n,0,1.3);co=np.float32(c);c=co*(.50+.62*n)[...,None];m=Image.new('L',(w,h),0);ImageDraw.Draw(m).text((w/2,h*.165),txt,font=ajusta(txt,150,w-190,1,lambda z:inter(z,'ExtraBold')),fill=255,anchor='mm');d=ImageDraw.Draw(m);d.rounded_rectangle((44,44,w-44,h-44),24,outline=255,width=12);m=cv2.GaussianBlur(np.asarray(m).astype(np.float32)/255,(0,0),2.4)[...,None];c=c*(1-m*.72);a=np.full((h,w),255,np.uint8);e=(r.random(w)*9).astype(int)
    for x in range(w):a[:e[x],x]=0;a[h-e[-x]-1:,x]=0
    return Image.fromarray(np.dstack((np.clip(c,0,255).astype(np.uint8),a)))
def seda(w,h,sem=1,c=(240,196,196)):
    """papel de seda arrugado"""
    r=np.random.default_rng(sem);v=np.zeros((h,w),np.float32);y,x=np.mgrid[0:h,0:w].astype(np.float32)
    for k in range(4):
        n=int(26*1.9**k);P=np.stack([r.random(n)*w,r.random(n)*h],1).astype(np.float32);m=np.full(x[::2,::2].shape,255,np.uint8);m[(P[:,1]//2).astype(int),(P[:,0]//2).astype(int)]=0;_,lb=cv2.distanceTransformWithLabels(m,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL);gx,gy=r.normal(0,1,lb.max()+1),r.normal(0,1,lb.max()+1);L=lb;f=(gx[L]*(x[::2,::2]-P[np.clip(L-1,0,n-1),0]*0-w/2)/w*2.4+gy[L]*.8).astype(np.float32);v+=cv2.resize(cv2.GaussianBlur(f,(0,0),1.0+(3-k)*1.1),(w,h),interpolation=cv2.INTER_LINEAR)*.085/(1+k*.25)
    v+=ruido(h,w,3,r,2)*.03;I=np.float32(c)*(1.0+v)[...,None];return np.clip(I,0,255).astype(np.uint8)
def celular(pant,k=1.4,W_=930,H_=1760):
    """celular con una pantalla de verdad (imagen RGB de cualquier tamaño con proporción 878x1708)"""
    global _cel
    try:_cel
    except NameError:ma,sc=telefono(int(W_*k),int(H_*k));_cel=np.asarray(ma).copy(),(np.asarray(sc)/255.).astype(np.float32)[...,None]
    ma,sc=_cel;b=int(26*k);h,w=ma.shape[:2];o=ma.copy();z=cv2.resize(pant,(w-2*b,h-2*b),interpolation=cv2.INTER_AREA);q=sc[b:h-b,b:w-b];r=o[b:h-b,b:w-b,:3].astype(np.float32);o[b:h-b,b:w-b,:3]=np.clip(r*(1-q)+z*q,0,255);return o
