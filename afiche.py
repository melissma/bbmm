#!/usr/bin/env python3
"""Carrusel de Instagram de Arrebol (3 imágenes 1080x1350). Uso: python3 afiche.py guion.json carpeta/prefijo
guion: {"titulo": "...", "foto": "i-lapiz-labio", "ids": [4 productos]}"""
import sys,json,subprocess,os
from PIL import Image,ImageDraw,ImageFont
T=os.environ.get('TIENDA','/home/claude/arrebol-maquillaje');W,H=1080,1350
g=json.load(open(sys.argv[1]));pre=sys.argv[2]
P={p['id']:p for p in json.loads(subprocess.check_output(['node','-e','global.window={};require(process.argv[1]);console.log(JSON.stringify(window.PRODUCTOS))',os.path.abspath(T)+'/productos.js']))}
def lora(s):
    f=ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/Lora-Variable.ttf',s);f.set_variation_by_axes([700]);return f
inter=lambda s,w='SemiBold':ImageFont.truetype(f'/usr/share/fonts/opentype/inter/InterDisplay-{w}.otf',s)
VINO,ROJO,ROSA,LILA=(74,14,34),(201,16,43),(248,213,211),(211,200,245)
plata=lambda n:'$'+f'{n:,}'.replace(',','.')
def cubre(f,w,h,cy=.5):
    im=Image.open(f'{T}/img/{f}.jpg').convert('RGB');k=max(w/im.width,h/im.height);im=im.resize((round(im.width*k)+1,round(im.height*k)+1),Image.LANCZOS)
    x,y=(im.width-w)//2,int((im.height-h)*cy);return im.crop((x,y,x+w,y+h))
def texto(d,t,x,y,f,c,w,e=1.1):
    l=''
    for p in t.split()+[None]:
        n=(l+' '+(p or '')).strip()
        if p is None or d.textlength(n,font=f)>w:
            d.text((x,y),l,font=f,fill=c);y+=int(f.size*e);l=p
        else:l=n
    return y
tz=Image.open(f'{T}/img/trazo-rojo.webp').convert('RGBA')
def logo(im,x,y,w):
    t=tz.resize((w,int(tz.height*w/tz.width)),Image.LANCZOS);im.paste(t,(x,y),t);ImageDraw.Draw(im).text((x+w*.47,y+t.height/2),'Arrebol',font=lora(int(w*.2)),fill='white',anchor='mm')
def redondo(im,r=36):
    m=Image.new('L',im.size,0);ImageDraw.Draw(m).rounded_rectangle((0,0,*im.size),r,fill=255);return m
# 1 portada
a=Image.new('RGB',(W,H),ROSA);a.paste(cubre(g['foto'],W,800,.2),(0,0));d=ImageDraw.Draw(a);logo(a,60,690,470)
y=texto(d,g['titulo'],70,900,lora(92),VINO,940);d.text((70,y+22),'Tienda de Medellín. Desliza para ver precios.',font=inter(42,'Medium'),fill=VINO);a.save(pre+'-1.jpg',quality=92)
# 2 productos
b=Image.new('RGB',(W,H),(252,236,234));d=ImageDraw.Draw(b);L=[P[i] for i in g['ids']]
for i,p in enumerate(L):
    x,y=50+(i%2)*500,50+(i//2)*565;im=cubre(p['f'][0],480,360);b.paste(im,(x,y),redondo(im))
    f=inter(50,'Bold');w=d.textlength(plata(p['p']),font=f);d.rounded_rectangle((x+18,y+322,x+w+66,y+402),40,fill=ROJO);d.text((x+42,y+362),plata(p['p']),font=f,fill='white',anchor='lm')
    d.text((x+6,y+418),p['b'],font=inter(30,'Medium'),fill=(122,68,82));n=p['n'].split(',');d.text((x+6,y+454),n[0],font=lora(38 if len(n[0])<20 else 32),fill=VINO)
    if len(n)>1:d.text((x+6,y+502),n[1].strip(),font=inter(29,'Regular'),fill=VINO)
s=sum(p['p'] for p in L);d.text((W/2,1234),f'Los {len(L)} por {plata(s)}',font=lora(60),fill=ROJO,anchor='mm')
d.text((W/2,1298),'Más envío. Fotos ilustrativas.',font=inter(32,'Medium'),fill=VINO,anchor='mm');b.save(pre+'-2.jpg',quality=92)
# 3 cómo pedir
c=Image.new('RGB',(W,H),LILA);d=ImageDraw.Draw(c);d.text((70,90),'Pedir es así',font=lora(104),fill=VINO);y=300
for t,s2 in (('Entra a la página','Pruébate los tonos de labial en pantalla.'),('Llena tu bolsa','Escoge productos, tono y cantidad.'),('Envía el pedido por WhatsApp','Confirmamos disponibilidad y envío, y pagas por Nequi.')):
    d.rounded_rectangle((70,y,1010,y+196),36,fill='white');d.text((112,y+42),t,font=lora(50),fill=VINO);d.text((112,y+118),s2,font=inter(33,'Regular'),fill=VINO);y+=222
t='arrebol-maquillaje.netlify.app';f=inter(48,'SemiBold');w=d.textlength(t,font=f);d.rounded_rectangle((W/2-w/2-44,1010,W/2+w/2+44,1118),54,fill=VINO);d.text((W/2,1064),t,font=f,fill='white',anchor='mm')
logo(c,345,1160,390);c.save(pre+'-3.jpg',quality=92);print(plata(s))
