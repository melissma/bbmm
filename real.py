"""Cámara de comercial sobre fotos macro REALES (fotos/r-*.jpg): acercamientos, enfoque, profundidad y luz que pasa por la textura.
toma(foto,a,b,u,t) -> cuadro 1080x1920. a y b = [centro x, centro y, ancho] en fracciones de la foto."""
import os,numpy as np,cv2
from math import sin,pi
A=os.path.dirname(os.path.abspath(__file__));W,H=1080,1920;_c={}
def carga(f):
    if f not in _c:
        I=cv2.imread(f'{A}/fotos/{f}.jpg');g=cv2.cvtColor(I,cv2.COLOR_BGR2GRAY).astype(np.float32)
        e=np.log1p(cv2.GaussianBlur(np.abs(cv2.Laplacian(cv2.GaussianBlur(g,(0,0),1.5),cv2.CV_32F)),(0,0),28));lo,hi=np.percentile(e,(8,94));m=cv2.GaussianBlur(np.clip((e-lo)/(hi-lo+1e-6),0,1),(0,0),45)
        _c[f]=(I,cv2.resize(m,(I.shape[1]//8,I.shape[0]//8)))
    return _c[f]
_g=[np.random.default_rng(i).normal(0,3.2,(H//2,W//2,1)).astype(np.float32) for i in range(6)];_g=[cv2.resize(x,(W,H),interpolation=cv2.INTER_LINEAR)[...,None] for x in _g]
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);dia=(xx*.8+yy*.45)/(W*.8+H*.45)
vig=(1-.20*np.clip(((xx/W-.5)**2*1.5+(yy/H-.5)**2)*2.1,0,1))[...,None]
su=lambda x:x*x*(3-2*x)
def toma(f,a,b,u,t,k=0):
    I,m=carga(f);ih,iw=I.shape[:2];u=min(max(u,0),1);q=.35*u+.65*su(u)
    w=(a[2]+(b[2]-a[2])*q)*iw*(1+.05*max(0,1-t/.16)**2);w=min(w,iw*.995,ih*W/H*.995);h=w*H/W
    cx=(a[0]+(b[0]-a[0])*q)*iw+w*.004*(sin(t*2.3+k)+.6*sin(t*5.1+k*2));cy=(a[1]+(b[1]-a[1])*q)*ih+w*.004*(sin(t*1.9+k*3)+.5*sin(t*4.3))
    cx=min(max(cx,w/2+w*.02),iw-w/2-w*.02);cy=min(max(cy,h/2+w*.02),ih-h/2-w*.02);s=w/W
    s,cx,cy,w=[np.float32(z) for z in(s,cx,cy,w)];X=(xx-W/2)*s+cx;Y=(yy-H/2)*s+cy
    # profundidad: lo enfocado se mueve un poco más que el fondo
    M=cv2.remap(m,(X/8).astype(np.float32),(Y/8).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);d=np.float32((u-.5)*w*.034);X=X-M*d*(1 if k%2 else -1);Y=Y-M*d*.45
    F=cv2.remap(I,X.astype(np.float32),Y.astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT).astype(np.float32)
    if t<.26:F=cv2.GaussianBlur(F,(0,0),.1+15*(1-t/.26)**2)
    # luz que recorre la textura: resalta relieve y brillos, no lava el color
    p=-.25+1.5*u;ba=np.exp(-((dia-p)/.13)**2)[...,None];bl=cv2.GaussianBlur(F,(0,0),7);F=F+(F-bl)*(.22+1.15*ba)+F*ba*.13
    F=(F-128)*1.035+128;return np.clip(F*vig+_g[int(t*30)%6],0,255).astype(np.uint8)[...,::-1]
