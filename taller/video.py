#!/usr/bin/env python3
"""Videos verticales de Sereno (1080x1920, 30 fps) con fotos reales y música propia. Los dos avisos legales van en todos los cuadros.
Uso: python3 video.py guion.json salida.mp4 [--cuadros carpeta]
{"bpm":104,"musica":"regueton","semilla":1,"escenas":[
 {"tomas":[["foto",[cx,cy,ancho],[cx,cy,ancho],tiempos]],"txt":"gancho","id":"producto","cant":4,"suma":1,"cuenta":1}, {"cierre":"texto"}]}
Los precios salen de ../catalogo.json."""
import sys,json,subprocess,os,tempfile,wave,shutil
import numpy as np
from PIL import Image,ImageDraw,ImageFont
A=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,A);import real as RL,musica as MU
W,H,FPS=1080,1920,30;g=json.load(open(sys.argv[1]));out=sys.argv[2];B=60/g['bpm'];P={p['id']:p for p in json.load(open(A+'/../catalogo.json',encoding='utf8'))['productos'] if not p.get('ag') and not p.get('off')}
G='/usr/share/fonts/truetype/google-fonts/ofl/'
def bit(s):f=ImageFont.truetype(G+'bitter/Bitter[wght].ttf',s);f.set_variation_by_axes([800]);return f
def dm(s,w=600):f=ImageFont.truetype(G+'dmsans/DMSans[opsz,wght].ttf',s);f.set_variation_by_axes([14,w]);return f
BOT,HON,LIM=(15,59,46),(10,42,33),(220,227,91);plata=lambda n:'$'+f'{n:,}'.replace(',','.')
_d=ImageDraw.Draw(Image.new('RGB',(9,9)))
def lineas(t,f,w):
    r=[];l=''
    for p in t.split():
        n=(l+' '+p).strip()
        if _d.textlength(n,font=f)>w and l:r.append(l);l=p
        else:l=n
    return r+[l]
def ajusta(t,mx,w,n):
    s=mx
    while len(lineas(t,bit(s),w))>n or max(_d.textlength(l,font=bit(s)) for l in lineas(t,bit(s),w))>w:s-=4
    return bit(s)
def texto(d,t,x,y,f,c,w,e=1.1,a='la'):
    for l in lineas(t,f,w):d.text((x,y),l,font=f,fill=c,anchor=a);y+=int(f.size*e)
    return y
ease=lambda t:1-(1-min(max(t,0),1))**3;capa=lambda:Image.new('RGBA',(W,H),(0,0,0,0))
def pega(fr,c,dy=0,a=1):
    if a<=0:return
    if a<1:c=c.copy();c.putalpha(c.getchannel('A').point(lambda v:int(v*a)))
    fr.paste(c,(0,int(dy)),c)
LEY=capa();d=ImageDraw.Draw(LEY);d.rounded_rectangle((60,170,196,240),16,fill=LIM);d.text((128,204),'+18',font=bit(42),fill=HON,anchor='mm');d.text((220,204),'Sereno',font=bit(48),fill='white',anchor='lm')
texto(d,'Prohíbase el expendio de bebidas embriagantes a menores de edad. El exceso de alcohol es perjudicial para la salud.',60,1486,dm(31,600),'white',860,1.28)
ilu=capa();ImageDraw.Draw(ilu).text((1020,204),'Fotos ilustrativas',font=dm(28,500),fill=(235,240,235),anchor='rm')
ma=lambda v:Image.fromarray((np.repeat(v[:,None],W,1)*255).astype('uint8'));y=np.arange(H);z=np.clip((y-880)/520,0,1)
bajo=ma(z*z*(3-2*z)*.90);alto=ma(np.clip(1-y/900,0,1)**1.3*.72);poco=ma(np.clip(1-y/420,0,1)*.5);som=Image.new('RGB',(W,H),(4,18,13))
E=[];ev=[];lleva=0
def pil(d,x,y,t,f,fo,co,h=150,px=42):
    w=d.textlength(t,font=f);d.rounded_rectangle((x,y,x+w+2*px,y+h),26,fill=fo);d.text((x+px,y+h/2),t,font=f,fill=co,anchor='lm');return w+2*px
def escena(s):
    global lleva
    T=s['tomas'];n=sum(x[3] for x in T)*B;ac=[0];t0=sum(e[0] for e in E)
    for x in T:ac.append(ac[-1]+x[3]*B)
    if t0:ev.append((t0,'corte'))
    for x in ac[1:-1]:ev.append((t0+x,'corte'))
    a,b,c=capa(),capa(),capa();sale=s.get('sale',.5)*B
    if s.get('txt'):texto(ImageDraw.Draw(a),s['txt'],60,290,ajusta(s['txt'],122,920,3),'white',920,1.05)
    if s.get('id'):
        p=P[s['id']];q=s.get('cant',1);v=p['p']*q;antes=lleva;lleva+=v;d=ImageDraw.Draw(b);nom=(f'{q} x ' if q>1 else '')+p['b'];f=ajusta(nom,84,880,1)
        w=pil(d,60,1110,plata(v),bit(104),LIM,HON)
        if s.get('suma') and antes:pil(d,60+w+22,1142,'Va en '+plata(lleva),dm(42,700),(255,255,255),BOT,86,26)
        d.text((60,1290),nom,font=f,fill='white');d.text((62,1290+f.size*1.2+4),f"{p['n']}, {p['x']}",font=dm(44,500),fill=(226,236,228))
        if s.get('cuenta'):
            sale=6*B;d=ImageDraw.Draw(c);d.text((60,1290),nom,font=f,fill='white');d.text((62,1290+f.size*1.2+4),f"{p['n']}, {p['x']}",font=dm(44,500),fill=(226,236,228));ev.extend((t0+j*2*B,'tic') for j in range(3));ev.append((t0+sale,'golpe'))
        ev.append((t0+sale,'caja'))
    if s.get('total'):
        ev.append((t0,'golpe'));d=ImageDraw.Draw(b);d.text((62,1050),s['total'],font=dm(48,600),fill='white');pil(d,60,1125,plata(lleva),bit(150),LIM,HON,210,50);d.text((62,1362),'más el domicilio a tu barrio',font=dm(44,500),fill=(226,236,228));sale=0
    def q(t):
        i=0
        while i<len(T)-1 and t>=ac[i+1]-1e-6:i+=1
        x=T[i];fr=Image.fromarray(RL.toma(x[0],x[1],x[2],(t-ac[i])/(ac[i+1]-ac[i]),t-ac[i],i));fr.paste(som,(0,0),alto if s.get('txt') else poco);fr.paste(som,(0,0),bajo);pega(fr,LEY);pega(fr,ilu)
        if s.get('txt'):pega(fr,a,26*(1-ease(t/.35)),.5+.5*ease(t/.2))
        if s.get('cuenta') and t<sale:
            j=int(t/(2*B));u=(t-j*2*B)/(2*B);pega(fr,c);ImageDraw.Draw(fr).text((60,1190),str(3-j),font=bit(int(250-50*ease(u*2))),fill=LIM,anchor='lm')
        else:pega(fr,b,50*(1-ease((t-sale)/.3)),ease((t-sale)/.18) if sale else 1)
        return fr
    E.append((n,q))
def cierre(s):
    n=s.get('b',6)*B;ev.append((sum(e[0] for e in E),'cierre'));a=capa();d=ImageDraw.Draw(a);d.text((60,430),'Sereno',font=bit(190),fill=LIM);y=texto(d,s['cierre'],64,700,ajusta(s['cierre'],80,880,3),'white',880,1.12)
    b=capa();d=ImageDraw.Draw(b);d.text((64,y+40),'Pide por WhatsApp',font=dm(46,500),fill=(226,236,228));pil(d,60,y+108,'316 463 4353',bit(92),LIM,HON);d.text((64,y+296),'Entregamos con cédula en mano. Si tomas, no manejes.',font=dm(35,500),fill=(226,236,228))
    def q(t):
        fr=Image.new('RGB',(W,H),BOT);pega(fr,LEY);pega(fr,a,30*(1-ease(t/.35)),.3+.7*ease(t/.3));pega(fr,b,30*(1-ease((t-.35)/.3)),ease((t-.35)/.25));return fr
    E.append((n,q))
for s in g['escenas']:(cierre if s.get('cierre') else escena)(s)
if '--cuadros' in sys.argv:
    d=sys.argv[sys.argv.index('--cuadros')+1];os.makedirs(d,exist_ok=True)
    for i,(n,q) in enumerate(E):q(n*.93).resize((360,640)).save(f'{d}/{i:02}.png')
    sys.exit()
tmp=tempfile.mkdtemp();cor=[0]
for n,_ in E:cor.append(cor[-1]+n)
N=round(cor[-1]*FPS);w=wave.open(tmp+'/m.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(44100);w.writeframes(MU.hacer(N/FPS,B,g['musica'],g.get('semilla',1),sorted(ev)).tobytes());w.close()
ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',tmp+'/m.wav','-c:v','libx264','-crf','23','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',tmp+'/v.mp4'],stdin=subprocess.PIPE);i=0
for k in range(N):
    t=k/FPS
    while i<len(E)-1 and t>=cor[i+1]-1e-6:i+=1
    ff.stdin.write(E[i][1](t-cor[i]).tobytes())
ff.stdin.close();assert ff.wait()==0;shutil.move(tmp+'/v.mp4',out);print(out,round(N/FPS,1),'s',plata(lleva))
