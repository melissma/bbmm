#!/usr/bin/env python3
"""Marco de Arrebol para fotos reales de producto. Uso: python3 marco.py foto.jpg img/n-ID.jpg  (o desde otro script: marco(imagen)).
Deja 640x800: fondo rosa de la tienda, línea vino delgada y la firma pequeña. Con fondo blanco el producto queda sobre el rosa;
con foto de ambiente queda montada como una lámina. No tapa, no recolorea ni retoca el producto."""
import os,sys
import numpy as np
from PIL import Image,ImageDraw,ImageFilter,ImageFont
A=os.path.dirname(os.path.abspath(__file__));T=os.environ.get('TIENDA','/home/claude/arrebol-maquillaje')
W,H=640,800;VINO=(74,14,34)
def _fondo():
    y,x=np.mgrid[0:H,0:W].astype(np.float32);d=np.clip(np.hypot((x-W/2)/(W*.75),(y-H*.44)/(H*.7)),0,1)[...,None]
    return np.float32([255,247,245])*(1-d)+np.float32([249,221,218])*d
_F=_fondo()
def _firma(im):
    t=Image.open(T+'/img/trazo-rojo.webp').convert('RGBA');t=t.resize((132,round(132*t.height/t.width)) if t.width/t.height>2 else (132,44),Image.LANCZOS)
    f=ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/Lora-Variable.ttf',23);f.set_variation_by_axes([700])
    cy=H-45;im.paste(t,(W//2-t.width//2,cy-t.height//2),t);ImageDraw.Draw(im).text((W//2-3,cy-2),'Arrebol',font=f,fill='white',anchor='mm')
def blanca(a):
    b=np.concatenate([a[:3].reshape(-1,3),a[-3:].reshape(-1,3),a[:,:3].reshape(-1,3),a[:,-3:].reshape(-1,3)]);return (b.min(1)>243).mean()
def marco(foto,modo=None,firma=True):
    p=foto.convert('RGB');a=np.asarray(p);corte=modo=='corte' or (modo is None and blanca(a)>.62)
    aw,ah=(500,590) if corte else (556,628);k=min(aw/p.width,ah/p.height,2.3);w,h=round(p.width*k),round(p.height*k)
    p=p.resize((w,h),Image.LANCZOS)
    if k>1.05:p=p.filter(ImageFilter.UnsharpMask(1.4,55,2))
    x=(W-w)//2;y=36+(676-h)//2;f=_F.copy()
    if corte:
        q=np.asarray(p).astype(np.float32);q=np.clip((q-6)/(249-6)*255,0,255)
        # borde suave para que no se note el recorte
        yy,xx=np.mgrid[0:h,0:w];b=np.clip(np.minimum(np.minimum(xx,w-1-xx),np.minimum(yy,h-1-yy))/7.,0,1)[...,None];q=np.where(q.min(2,keepdims=True)>225,q*b+255*(1-b),q)
        s=Image.new('L',(W,H),0);ImageDraw.Draw(s).ellipse((x+w*.08,y+h-16,x+w*.92,y+h+20),fill=60);s=np.asarray(s.filter(ImageFilter.GaussianBlur(14))).astype(np.float32)[...,None]/255
        f=f*(1-s)+np.float32([190,120,125])*s;f[y:y+h,x:x+w]=f[y:y+h,x:x+w]*q/255
        im=Image.fromarray(np.clip(f,0,255).astype(np.uint8))
    else:
        s=Image.new('L',(W,H),0);ImageDraw.Draw(s).rectangle((x+4,y+12,x+w-4,y+h+12),fill=85);s=np.asarray(s.filter(ImageFilter.GaussianBlur(16))).astype(np.float32)[...,None]/255
        f=f*(1-s)+np.float32([150,70,85])*s;im=Image.fromarray(np.clip(f,0,255).astype(np.uint8))
        ImageDraw.Draw(im).rectangle((x-7,y-7,x+w+6,y+h+6),fill='white');im.paste(p,(x,y))
    d=ImageDraw.Draw(im,'RGBA')
    for r,c in ((16,(*VINO,120)),(21,(*VINO,45))):
        g=66 if firma else 0;b=H-45
        d.line([(W//2-g-(12 if g else 0),b),(r,b)] if 0 else [(r,r),(W-r-1,r)],fill=c);d.line([(r,r),(r,H-r-1)],fill=c);d.line([(W-r-1,r),(W-r-1,H-r-1)],fill=c);d.line([(r,H-r-1),(W-r-1,H-r-1)],fill=c)
    if firma:_firma(im)
    return im
def guarda(im,ruta,tope=150000):
    q=88
    while 1:
        im.save(ruta,'JPEG',quality=q,optimize=True,progressive=True)
        if os.path.getsize(ruta)<tope or q<50:return
        q-=6
if __name__=='__main__':guarda(marco(Image.open(sys.argv[1])),sys.argv[2])
