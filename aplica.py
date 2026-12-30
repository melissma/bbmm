#!/usr/bin/env python3
"""Pasa a catalogo.json lo que Miguel Ángel guardó en su panel. Uso: python3 aplica.py cambios.json [carpeta con las fotos]
cambios.json: lista de {"k": id del cambio, "producto": "<texto JSON>", "foto": id de la foto o ""}. La foto se busca como <carpeta>/<id>.*
Deja una línea por producto y pone man:1. Después: node revisar.js <tienda>. No escribe costos."""
import glob,json,os,re,sys
from PIL import Image,ImageOps
A=os.path.dirname(os.path.abspath(__file__));F=A+'/catalogo.json';F=os.environ.get('CATALOGO',F);t=open(F,encoding='utf8').read();ok=0
VAL={'id','a','v','s','k','w','z','b','n','c','p','x','d','f','il','ag','off','man','t','r','o'}
for c in json.load(open(sys.argv[1],encoding='utf8')):
    try:
        p={k:v for k,v in json.loads(c['producto']).items() if k in VAL};i=p['id'];assert re.fullmatch(r'[a-z0-9-]{3,40}',i),'id raro'
        assert not re.search(r'[<>]',json.dumps(p)),'tiene < o >';p['man']=1;viejo=re.search(r'^  \{"id":"%s".*$'%re.escape(i),t,re.M)
        if c.get('foto'):
            r=glob.glob(f"{sys.argv[2]}/{c['foto']}*")[0];im=ImageOps.fit(ImageOps.exif_transpose(Image.open(r)).convert('RGB'),(640,800),Image.LANCZOS);q=86;n='n-'+i;o=f'{os.path.dirname(F)}/img/{n}.jpg'
            while 1:
                im.save(o,'JPEG',quality=q,optimize=True)
                if os.path.getsize(o)<190000 or q<40:break
                q-=8
            p['f']=[n];p.pop('il',None)
        elif not viejo and p['f'][0].startswith('n-') and not os.path.exists(f"{A}/img/{p['f'][0]}.jpg"):raise ValueError('falta la foto')
        l='  '+json.dumps({'id':i,**p},ensure_ascii=False,separators=(',',':'))
        if viejo:t=t.replace(viejo.group(0),l+(',' if viejo.group(0).endswith(',') else ''))
        else:t=t.replace('"productos":[\n','"productos":[\n'+l+',\n',1)
        json.loads(t);ok+=1;print('listo',c['k'],i,'cambiado' if viejo else 'nuevo')
    except Exception as e:print('NO',c.get('k'),type(e).__name__,e)
if ok:open(F,'w',encoding='utf8').write(t)
