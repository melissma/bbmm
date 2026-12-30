"""Cámara de comercial sobre fotos macro REALES (fotos/r-*.jpg): acercamientos, enfoque, profundidad y luz que pasa por la textura.
toma(foto,a,b,u,t) -> cuadro 1080x1920. a y b = [centro x, centro y, ancho] en fracciones de la foto."""
import os,numpy as np,cv2
from math import sin,pi
A=os.path.dirname(os.path.abspath(__file__));W,H=1080,1920;_c={}
def carga(f):
    if f not in _c:
        I=cv2.imread(f'{A}/../fotos/{f}.jpg');g=cv2.cvtColor(I,cv2.COLOR_BGR2GRAY).astype(np.float32)
        e=np.log1p(cv2.GaussianBlur(np.abs(cv2.Laplacian(cv2.GaussianBlur(g,(0,0),1.5),cv2.CV_32F)),(0,0),28));lo,hi=np.percentile(e,(8,94));m=cv2.GaussianBlur(np.clip((e-lo)/(hi-lo+1e-6),0,1),(0,0),45)
        r=np.random.default_rng(3);fa=cv2.resize((r.random((I.shape[0]//5,I.shape[1]//5))*6.283).astype(np.float32),(I.shape[1],I.shape[0]),interpolation=cv2.INTER_NEAREST)
        po=None
        if f=='r-brocha':  # la brocha queda quieta y su polvo, que es real, sale volando
            b=np.zeros(g.shape,np.uint8);cv2.fillPoly(b,[np.array(p,np.int32) for p in ([(0,545),(400,545),(520,470),(570,446),(615,452),(672,515),(712,610),(738,735),(735,820),(712,872),(668,890),(600,862),(500,795),(403,742),(0,745)],[(668,1046),(720,1050),(960,1092),(1273,1015),(1273,1240),(1035,1322),(930,1428),(890,1420),(770,1345),(685,1262),(640,1150),(642,1090)])],255);b=cv2.GaussianBlur(b,(0,0),5).astype(np.float32)[...,None]/255;q=cv2.GaussianBlur(cv2.dilate(b,np.ones((61,61))),(0,0),7)[...,None];te=lambda P,h,w:np.tile(np.hstack([np.vstack([P,P[::-1]]),np.vstack([P,P[::-1]])[:,::-1]]),(h//P.shape[0]//2+1,w//P.shape[1]//2+1,1))[:h,:w];rel=te(I[130:430,700:1030],*g.shape);rel[930:]=te(I[1310:1600,370:600],g.shape[0]-930,g.shape[1]);rel=rel*np.clip((np.arange(g.shape[1])/g.shape[1]-.42)*6,0,1)[None,:,None];po=(I*b).astype(np.uint8),(I*(1-q)+rel*q*.75).astype(np.uint8),1-cv2.GaussianBlur(b[...,0],(0,0),2)*.93
        _c[f]=(I,cv2.resize(m,(I.shape[1]//8,I.shape[0]//8)).astype(np.float32),fa,po)
    return _c[f]
_g=[np.random.default_rng(i).normal(0,3.2,(H//2,W//2,1)).astype(np.float32) for i in range(6)];_g=[cv2.resize(x,(W,H),interpolation=cv2.INTER_LINEAR)[...,None] for x in _g]
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);dia=(xx*.8+yy*.45)/(W*.8+H*.45)
vig=np.float32(1-.20*np.clip(((xx/W-.5)**2*1.5+(yy/H-.5)**2)*2.1,0,1))[...,None]
def borra(x,q):return cv2.resize(cv2.GaussianBlur(cv2.resize(x,(W//3,H//3),interpolation=cv2.INTER_AREA),(0,0),q/3),(W,H),interpolation=cv2.INTER_LINEAR)
POLVO={'r-polvos':(120,190,235),'r-coral':(120,130,245),'r-sombra':(110,170,215),'r-mezcla':(130,150,240)};_m={}
def motas(f,t,k):
    # polvo fino flotando, fuera de foco, del color del producto
    if (f,k) not in _m:
        r=np.random.default_rng(len(f)*7+k);n=95;_m[f,k]=(r.random((n,2))*[W,H],r.normal(0,1,(n,2))*[26,20]+[14,-34],r.uniform(1,3.4,n)**1.55,r.random(n)*6.28,r.uniform(.25,1,n))
    p,v,ra,fi,al=_m[f,k];L=np.zeros((H//2,W//2),np.float32)
    for (x,y),(a,b),q,c,z in zip(p,v,ra,fi,al):
        x=(x+a*t+9*sin(t*1.3+c))%W;y=(y+b*t+6*sin(t*.9+c*2))%H;cv2.circle(L,(int(x*8),int(y*8)),int(q*8),float(z*(.55+.45*sin(t*3+c))*(150/(1+q*.55))),-1,cv2.LINE_AA,4)
    return cv2.resize(cv2.GaussianBlur(L,(0,0),1.1),(W,H))[...,None]*np.float32(POLVO[f])/255
su=lambda x:x*x*(3-2*x)
def toma(f,a,b,u,t,k=0):
    I,m,fa,po=carga(f);ih,iw=I.shape[:2];u=min(max(u,0),1);q=.35*u+.65*su(u)
    w=(a[2]+(b[2]-a[2])*q)*iw*(1+.05*max(0,1-t/.16)**2);w=min(w,iw*.995,ih*W/H*.995);h=w*H/W
    cx=(a[0]+(b[0]-a[0])*q)*iw+w*.004*(sin(t*2.3+k)+.6*sin(t*5.1+k*2));cy=(a[1]+(b[1]-a[1])*q)*ih+w*.004*(sin(t*1.9+k*3)+.5*sin(t*4.3))
    cx=min(max(cx,w/2+w*.02),iw-w/2-w*.02);cy=min(max(cy,h/2+w*.02),ih-h/2-w*.02);s=w/W
    s,cx,cy,w=[np.float32(z) for z in(s,cx,cy,w)];X=(xx-np.float32(W/2))*s+cx;Y=(yy-np.float32(H/2))*s+cy
    # profundidad: lo enfocado se mueve un poco más que el fondo
    M=cv2.remap(m,(X/8).astype(np.float32),(Y/8).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);d=np.float32((u-.5)*w*.034);X=X-M*d*(1 if k%2 else -1);Y=Y-M*d*.45
    if po:
        e=.80+.42*(1-np.exp(-t*1.1));ox,oy=iw*.50,ih*.42;gi=.05*t;dx,dy=(X-ox)/e,(Y-oy+ih*.012*t*t)/e;Xp=(ox+dx*np.cos(gi)+dy*np.sin(gi)+iw*.006*np.sin(Y/ih*14+t*1.7)).astype(np.float32);Yp=(oy+dy*np.cos(gi)-dx*np.sin(gi)).astype(np.float32)
        F=cv2.remap(po[0],X.astype(np.float32),Y.astype(np.float32),cv2.INTER_CUBIC).astype(np.float32);G=cv2.remap(po[1],Xp,Yp,cv2.INTER_LINEAR).astype(np.float32);F=np.maximum(F,G*(1.25-.25*min(t/2,1))*cv2.remap(po[2],X.astype(np.float32),Y.astype(np.float32),cv2.INTER_LINEAR)[...,None])
    else:F=cv2.remap(I,X.astype(np.float32),Y.astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT).astype(np.float32)
    # el brillo titila como cuando uno mueve el producto bajo la luz
    mi=cv2.min(cv2.min(F[...,0],F[...,1]),F[...,2]);ho=cv2.max(mi-borra(mi,5)-10,0);ti=cv2.remap(fa,X[::3,::3].copy(),Y[::3,::3].copy(),cv2.INTER_NEAREST);on=np.sin(ti+np.float32(t*5.5)+(X[::3,::3]+Y[::3,::3])*np.float32(.012));on=np.maximum(on,0)**3;ho*=cv2.resize(on*np.float32(.95)-np.float32(.10),(W,H),interpolation=cv2.INTER_LINEAR);F=F+cv2.merge((ho,ho,ho))
    if f in POLVO:F=F+motas(f,t,k)
    if t<.26:F=cv2.GaussianBlur(F,(0,0),.1+15*(1-t/.26)**2)
    # luz que recorre la textura: resalta relieve y brillos, no lava el color
    p=-.25+1.5*u;ba=np.exp(-((dia-p)/.13)**2)[...,None];bl=borra(F,7);F=F+(F-bl)*(.22+1.15*ba)+F*ba*.13
    F=(F-128)*1.035+128;return np.clip(F*vig+_g[int(t*30)%6],0,255).astype(np.uint8)[...,::-1]
