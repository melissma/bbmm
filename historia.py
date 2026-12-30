# ───────── La historia de comprar en Arrebol (se carga desde viral.py) ─────────
# {"t":"tienda","ids":["..."],"pasos":["portada","probador","ficha","bolsa","datos","enviar"],"b":3,"num":1}  la página REAL en el celular (captura.js)
# {"t":"chat","ids":[...]}  el mensaje que arma la página          {"t":"ruta","ciudades":[...],"txt":"..."}  la guía cambia de ciudad
# {"t":"puerta","txt":"..."} timbre, se abre la puerta y ahí está la caja    {"t":"abre","txt":"..."} se destapa la caja
# {"t":"emocion","foto":"f-cara","txt":"..."} rostro a pantalla completa con luz que entra
# Nunca prometer aquí días de entrega, envío gratis ni cosas que la página no diga.
import hashlib
def captura(ids):
    ids=ids[:4];h=hashlib.md5((','.join(ids)+str(os.path.getmtime(A+'/catalogo.json'))).encode()).hexdigest()[:10];d=os.path.join(tempfile.gettempdir(),'arrebol_tienda',h)
    if not os.path.exists(d+'/r.json'):subprocess.run(['node',A+'/captura.js',T,d,','.join(ids)],check=True,stdout=subprocess.DEVNULL)
    return d,json.load(open(d+'/r.json'))
jp=lambda f:cv2.cvtColor(cv2.imread(f),cv2.COLOR_BGR2RGB)
ZC=878/412;BARRA=62
def _barra(w):  # barra de arriba del celular
    k=w/412;im=Image.new('RGB',(w,int(29*k)),'white');d=ImageDraw.Draw(im);d.text((26*k,15*k),'8:05',font=inter(int(14*k),'SemiBold'),fill=(30,20,24),anchor='lm');x=374*k;d.rounded_rectangle((x,9*k,x+22*k,20*k),3*k,outline=(30,20,24),width=max(1,int(k)));d.rectangle((x+2.5*k,11.5*k,x+16*k,17.5*k),fill=(30,20,24))
    for i in range(4):d.rectangle(((346+i*5)*k,(19-3*(i+1)*.8)*k,(349+i*5)*k,20*k),fill=(30,20,24))
    d.ellipse((w/2-6*k,8*k,w/2+6*k,20*k),fill=(14,10,12));return np.asarray(im)
def _toque(im,x,y,u):  # el dedo: círculo suave que se hunde y deja onda
    if u<-.25 or u>.6:return im
    k=im.shape[1]/412;o=im.copy();c=(int(x*k),int((y+29)*k));r=int((21-5*np.clip(1-abs(u)/.12,0,1))*k);a=.42*min(1,(u+.25)/.1)*np.clip((.45-u)/.15,0,1);cv2.circle(o,c,r,(70,40,50),-1,cv2.LINE_AA);im=cv2.addWeighted(o,a,im,1-a,0)
    if u>0:o=im.copy();cv2.circle(o,c,int((20+95*u)*k),(255,255,255),max(2,int(5*k*(1-u/.6))),cv2.LINE_AA);a=.75*(1-u/.6);im=cv2.addWeighted(o,a,im,1-a,0)
    return im
def _cartel(txt,num=None,y=292,sem=0):
    f=ajusta(txt,66,(740 if num else 800),2);ls=lineas(txt,f,740 if num else 800);w=int(max(_d.textlength(l,font=f) for l in ls))+(190 if num else 110);h=len(ls)*int(f.size*1.14)+62;p=MS.papel(w,h,(254,250,244),10,sem+3);d=ImageDraw.Draw(p)
    for i,l in enumerate(ls):d.text((150 if num else 55,28+i*int(f.size*1.14)),l,font=f,fill=VINO)
    if num:p.paste(MS.sello(str(num),d=104),(24,(h-104)//2),MS.sello(str(num),d=104))
    return Obj(p,W/2-10,y,(-1.6,1.3,-1.)[sem%3],1,None,2.4)
def _sale_cartel(fr,o,t,t0=.05):
    u=t-t0
    if u>0:sobre(fr,o,dict(esc=1+.30*np.exp(-u*15),a=min(1,u*14),alt=2.4+3*np.exp(-u*10)))
    return fr
TXT={'portada':'Entra a la tienda','probador':'Pruébate el tono en pantalla','ficha':'Elige el tuyo','bolsa':'Revisa tu bolsa','datos':'Dinos a dónde va','enviar':'Toca enviar. Eso es todo'}
TXTS={'portada':['Entra a la tienda','Abre la página','Mira con calma'],'probador':['Pruébate el tono en pantalla','Tócalo y míralo puesto','Tu tono, antes de pedirlo'],'ficha':['Elige el tuyo','Escoge tu tono','Ese es. Agrégalo'],'bolsa':['Revisa tu bolsa','Todo en tu bolsa','Tu bolsa, lista'],'datos':['Dinos a dónde va','Tu dirección, una sola vez','¿A dónde lo enviamos?'],'enviar':['Toca enviar. Eso es todo','Un toque y ya quedó','Listo. Así de fácil','Envías y nosotros seguimos']}
def _mesacel(sem):
    k=('cel',sem)
    if k not in _ms:m=MS.Mesa(1700,2700,SUP2,SEM+sem);m.lu=.42;m.fija(Obj(MS.atrezo('labial',220),1390,2140,17,1),1,1.2);m.fija(Obj(MS.atrezo('polvo' if SEM%2 else 'brochas',640),240,480,-20,1),.45);_ms[k]=m
    return _ms[k]
def tienda(s):
    ids=s['ids'];d,R=captura(ids);cap=os.path.dirname(d);m=_mesacel(3);cx,cy=850,1330;num=s.get('num',1);bs=s.get('b',3)
    PY=lambda y:cy-880+26+BARRA+y*ZC-6
    for j,ps in enumerate(s['pasos']):
        b=(bs[j] if isinstance(bs,list) else bs);n=b*B;ca=_cartel((s.get('txts') or {}).get(ps,TXTS[ps][(SEM+j)%len(TXTS[ps])]),num+j if num else None,sem=j);tq=[];im=[];cor=None
        if ps=='portada':P0=jp(cap+'/portada.jpg');k=P0.shape[1]/412;vh=int(772*k);cam=lambda u:(cx,cy-40+40*u,.90+.10*u,-3+3*u)
        elif ps=='probador':im=[jp(f'{cap}/probador{i}.jpg') for i in range(5)];Q=json.load(open(cap+'/probador.json'));N=min(5,max(3,int(b*1.0)));im=im[:N];tq=[(n*(i/N)+(.02 if i else -.2),Q[i][0],Q[i][1]) for i in range(N)];cam=lambda u:(cx-10,PY(290),1.16+.22*u,4-3*u)
        elif ps=='ficha':
            K=min(len(ids),3 if b>=4 else 2 if b>=3 else 1);im=[];tq=[]
            for q in range(K):im+=[jp(f'{d}/ficha{q}.jpg'),jp(f'{d}/tono{q}.jpg')];r=R[f'ok{q}'];tq.append((n*(q+.80)/K,r[0],r[1]))
            cam=lambda u:(cx+15*u,PY(330+110*u),1.05+.38*u,-4+5*u)
        elif ps=='bolsa':im=[jp(d+'/conbolsa.jpg'),jp(d+'/bolsa.jpg')];r=R['bolsa'];tq=[(n*.28,r[0],r[1])];cam=lambda u:(cx+60*(1-u),PY(180+190*u),1.42-.27*u,3-4*u)
        elif ps=='datos':im=[jp(f'{d}/datos{i}.jpg') for i in range(6)];cam=lambda u:(cx-20+30*u,PY(210+70*u),1.30+.12*u,-5+4*u)
        else:im=[jp(d+'/enviar.jpg')];r=R['enviar'];tq=[(n*.52,r[0],r[1])];cam=lambda u,r=r:(cx+(0,60,-50)[SEM%3]*(1-u),PY(r[1]-150+40*u),(1.55+.42*u,2.05-.38*u,1.30+.60*u)[SEM%3],(6-5*u,-6+4*u,2-3*u)[SEM%3])
        br=_barra((im[0] if im else P0).shape[1])
        for a,_,_ in tq:
            if a>0:fx(a,'toque',1.)
        if ps=='datos':[fx(n*(.12+.72*i/9)+float(RR.uniform(-.02,.02)),'tecla',.8) for i in range(10)]
        if ps=='enviar':fx(n*.52+.05,'envia',1.2)
        fx(0,'aire',.7);fx(.05,'papel',.5)
        def q(t,ps=ps,n=n,im=im,tq=tq,cam=cam,br=br,ca=ca,P0=(P0 if ps=='portada' else None)):
            u=t/n
            if ps=='portada':
                y=0
                for a,z in((.10,620),(.38,760),(.64,820)):y+=z*(1-np.exp(-max(u-a,0)*n*5.2)) if u>a else 0
                y=min(int(y*P0.shape[1]/412),P0.shape[0]-int(772*P0.shape[1]/412)-2);S_=P0[y:y+int(772*P0.shape[1]/412)]
            elif ps=='probador':i=max([0]+[j for j,(a,_,_) in enumerate(tq) if t>=a]);S_=im[i]
            elif ps=='ficha':
                K=len(im)//2;i=min(int(u*K),K-1);v=u*K-i;S_=im[2*i+(v>.42)]
                if .34<v<.50:z=int(170*(1-abs(v-.42)/.08))+1;S_=cv2.blur(S_,(1,z))  # pasada rápida del dedo
                if v<.10:z=int((1-suave(v/.10))*S_.shape[0]*.55);S_=np.vstack([np.full((z,S_.shape[1],3),(236,222,222),np.uint8),S_[:S_.shape[0]-z]])
            elif ps=='bolsa':S_=im[int(u>.36)]
            elif ps=='datos':S_=im[min(5,int(max(0,u-.08)/.15))]
            else:S_=im[0]
            S_=np.vstack([br,S_])
            for a,x,y in tq:S_=_toque(S_,x,y,t-a)
            ph=Obj(MS.celular(S_),cx,cy,-1.5,1/1.4,None,1.7);e=suave(u*.85+.08);c=cam(e);c=(c[0],c[1],c[2]*(1+.10*np.exp(-t*9)),c[3])
            f=m.cuadro(t+ini_,c,[(ph,{})],foco=1.4);_sale_cartel(f,ca,t);return pil(f)
        ini_=ini();E.append((n,q))
def chat(s):
    """el mensaje que la página deja listo; ejemplo, sin datos reales"""
    ps=[P[i] for i in s['ids'][:3]];n=s.get('b',5)*B;m=_mesacel(3);cx,cy=850,1330;k=3;w=412*k;h=801*k;ca=_cartel(s.get('txt','El mensaje ya va escrito'),s.get('num'),sem=1);fo=Image.fromarray((np.float32([250,238,234])*(1+MS.ruido(h//6,w//6,8,np.random.default_rng(2),2)*.03)[...,None]).clip(0,255).astype(np.uint8)).resize((w,h));d=ImageDraw.Draw(fo);d.rectangle((0,0,w,int(92*k)),fill=VINO);fo.paste(Image.fromarray(_barra(w)),(0,0));lo=MS.trazo(None,int(118*k));ImageDraw.Draw(lo).text((lo.width/2-4*k,lo.height/2-k),'Arrebol',font=lora(int(23*k)),fill='white',anchor='mm');fo.paste(lo,(int(14*k),int(43*k)),lo);d.text((w-18*k,62*k),'Chat de ejemplo',font=inter(int(13*k),'Medium'),fill=(246,220,220),anchor='rm')
    def globo(ls,yo):
        fr_,fb=inter(int(16*k),'Regular'),inter(int(16*k),'Bold');wm=max(_d.textlength(t,font=fb if b else fr_) for t,b in ls)+34*k;hh=int(len(ls)*24*k+26*k);g_=Image.new('RGBA',(int(wm),hh),(0,0,0,0));q=ImageDraw.Draw(g_);q.rounded_rectangle((0,0,wm-1,hh-1),16*k,fill=(248,205,203) if yo else (255,255,255))
        for i,(t,b) in enumerate(ls):q.text((17*k,12*k+i*24*k),t,font=fb if b else fr_,fill=(58,20,32))
        return g_
    L=[('Pedido AR-1230',1),('',0)]
    for i,p in enumerate(ps):L+=[(l,1) for l in lineas(f"{i+1}. {p['b']}, {p['n'].split(',')[0]}",inter(int(16*k),'Bold'),300*k)]+[('    Cantidad: 1',0)]
    L+=[('',0),('ENTREGAR A',1),('Recibe: Laura (ejemplo)',0),('Tu dirección, tu ciudad',0)];g1=globo(L,1);g2=globo([('¡Hola! Ya te confirmo existencias,',0),('la foto real y el envío.',0)],0);g3=globo([('¡Gracias!',0)],1);ts=[.06*n,.46*n,.76*n];gs=[(g1,1),(g2,0),(g3,1)];y=112*k;ys=[]
    for g_,_ in gs:ys.append(int(y));y+=g_.height+14*k
    fx(ts[0],'envia',1.2);fx(ts[1],'toque',.8);fx(ts[2],'envia',.8);fx(0,'papel',.5);i0=ini()
    def q(t):
        S_=fo.copy()
        for (g_,yo),y,t0 in zip(gs,ys,ts):
            v=(t-t0)/.2
            if v>0:e=ease(v);z=g_ if e>.99 else g_.resize((max(2,int(g_.width*(.7+.3*e))),max(2,int(g_.height*(.7+.3*e)))));S_.paste(z,(int(w-z.width-14*k) if yo else int(14*k),y+g_.height-z.height),z)
        u=t/n;ph=Obj(MS.celular(np.asarray(S_)),cx,cy,-1.5,1/1.4,None,1.7);e=suave(u);f=m.cuadro(t+i0,(cx,cy-190+130*e,1.24-.10*e,-3+4*e),[(ph,{})],foco=1.4);_sale_cartel(f,ca,t);return pil(f)
    E.append((n,q))
def _texto(txt,y=268,mx=112,n=3,abajo=False):return rotulo(txt,1480 if abajo else y,mx,900,n,74,not abajo)[0]
def _velo(fr,abajo=False,f=.62):
    z=np.clip(1-np.arange(H)/900,0,1)**1.2 if not abajo else np.clip((np.arange(H)-880)/560,0,1);z=(z*f).astype(np.float32)[:,None,None];return fr.astype(np.float32)*(1-z)+vino*z
def ilue(fr):return ilu(fr,'Empaque y fotos ilustrativas')
def ruta(s):
    cs=s.get('ciudades',['BOGOTÁ','CALI','CARTAGENA','PASTO','TU CIUDAD']);n=s.get('b',5)*B;m=MS.Mesa(1300,2100,'madera_clara' if SUP!='madera_clara' else 'lino',SEM+4);pk=[MS.paquete(1000,1050,c,s.get('para','TI'),4) for c in cs];ob=[Obj(p,650,1060,-3,1,None,3) for p in pk];pon=_texto(s.get('txt','Desde Medellín hasta tu ciudad'));N=len(cs);st=[n*.10+i*(n*.62/(N-1)) for i in range(N)];[fx(x,'sello',.9) for x in st[1:]];fx(.12,'trazo',.7);fx(0,'aire',.7)
    def q(t):
        i=max([0]+[j for j,x in enumerate(st) if t>=x]);x=t-st[i];u=t/n;f=m.cuadro(t,(745+30*u+sacude(t,st[i],5 if i else 0),1010-10*u,1.38+.22*suave(u),5-6*u),[(ob[i],{})],foco=1.8);f=_velo(f);return ilue(pon(f,t))
    E.append((n,q))
def puerta(s):
    n=s.get('b',6)*B;m=MS.Mesa(1500,2400,('madera','marmol','madera_clara')[SEM%3],SEM+6);m.fija(Obj(MS.tapete(txt=s.get('tapete',('HOLA','BIENVENIDA','HOLA, HOLA','LLEGASTE')[SEM%4]),c=((146,106,68),(98,84,78),(168,132,92),(134,84,72))[SEM%4]),750,1240,1.2,1),1,1.1);m.fija(Obj(MS.paquete(*((800,600),(700,640),(860,540))[SEM%3],s.get('ciudad','TU CASA'),s.get('para','TI'),SEM%9+1),750,1330,-5+SEM%7,1),1,4.2);pon=_texto(s.get('txt','¡Llegó!'));fx(.02,'timbre',1.);ab=.80;fx(ab-.12,'puerta',1);fx(ab+.55,'aire',.6)
    pri=not E
    def luz(t):
        a=ease((t-ab)/1.0)
        def L(F):  # la puerta se abre: una cuña de luz crece desde un lado
            d=((MS.xx if SEM%2 else W-MS.xx)+260)*np.float32(.93)-(MS.yy-900)*np.float32(.22);b=1500*a+20;k=1/(1+np.exp((d-b)/np.float32(46+60*a)));k=k*(1+.25*np.exp(-((d-b+60)/90)**2));l=(.34 if pri else .20)+(.78 if pri else .92)*k;return F*cv2.merge((l*1.05,l*.985,l*.88))
        return L
    def q(t):
        u=t/n;f=m.cuadro(t,(750+10*u,1210+70*suave(u),.86+.20*suave((t-ab*.6)/(n-ab*.6)),-2.4+3*u),luz=luz(t));f=_velo(f,f=.5);return ilue(pon(f,t,1.,ab+.1))
    E.append((n,q))
def abre(s):
    n=s.get('b',6)*B;m=MS.Mesa(1700,2400,SUP if 'madera' not in SUP and SUP!='lino' else ('marmol','lino_rosa','saten_vino')[SEM%3],SEM+7);cx,cy=850,1200;w,h=900,1080;r=np.random.default_rng(SEM);fo=MS.carton(w+44,h+44,5,(176,132,90));fo[:]=np.clip(fo*.92,0,255);y,x=np.mgrid[0:h+44,0:w+44].astype(np.float32);bo=np.minimum(np.minimum(x,w+44-x),np.minimum(y,h+44-y));se=MS.seda(w,h,SEM,[(243,200,200),(250,232,226),(232,178,184)][SEM%3]);in_=fo.copy();in_[22:-22,22:-22]=se;so=np.clip(bo/110,0,1)**.55;so=np.where(bo<22,1,.38+.62*so);in_=np.clip(in_*so[...,None],0,255).astype(np.uint8);ba=np.dstack((in_,np.full(in_.shape[:2],255,np.uint8)))
    m.fija(Obj(ba,cx,cy,0,1),1,3.4);cosas=[('labial',205,-250,-120,-16),('frascos',430,170,-300,6),('brochas',470,150,230,14),('barra',330,-250,300,10)] if SEM%2 else [('labial',205,270,60,15),('brochas',520,-130,-270,-8),('naranja',430,-190,190,6),('rizador',330,210,-330,12)]
    for a,wa,dx,dy,g_ in cosas:
        if a in('naranja','frascos'):continue
        m.fija(Obj(MS.atrezo(a,wa),cx+dx,cy+dy,g_,1),1 if a=='labial' else .8,1.6)
    tj=MS.tarjeta([(s.get('tarjeta','Para ti'),lora(74,) if False else MS.lora(74,True),VINO,1),('con cariño, Arrebol',inter(28,'Medium'),VINO2,1)],430,40,(255,250,244),6);tj=Obj(tj,cx+(-40 if SEM%2 else 40),cy+440,-4 if SEM%2 else 3,1,None,2.2);m.fija(tj,1,2.2)
    c=MS.carton(w+44,h+44,8);LL=c[:,:(w+44)//2].copy();RR_=c[:,(w+44)//2:].copy();ci=np.float32([222,186,132])
    pon=_texto(s.get('txt','El mejor momento: destaparlo'),mx=96,n=2);t1,t2=.08*n,.32*n;fx(t1,'cinta',1.1);fx(t2-.05,'carton',1.1);fx(t2+.30,'papel',.9);fx(t2+.12,'brillo',1.);mo=[(r.uniform(0,W),r.uniform(0,H),r.normal(0,1,2)*[18,14]+[6,-26],r.uniform(1.4,4.2),r.uniform(0,6.3)) for _ in range(70)]
    cu=MS.carton(w+44,h+44,8).astype(np.float32);yc=np.arange(w+44);cen=(w+44)/2;cin=np.exp(-((yc-cen)/54.)**8)*.62
    def tapa(t):
        u=np.clip((t-t1)/(.20*n),0,1);k=cu.copy();y=np.arange(h+44);v=(y>u*(h+44)*1.04).astype(np.float32);a=cin[None,:]*v[:,None];k=k*(1-a[...,None])+ci*a[...,None];k[:,int(cen)-2:int(cen)+3]*=.45;return np.dstack((np.clip(k,0,255).astype(np.uint8),np.full(k.shape[:2],255,np.uint8)))
    X0,Y0=cx-(w+44)/2,cy-(h+44)/2;hw=(w+44)//2
    def solapa(img,izq,a):  # gira sobre el borde; a de 0 (cerrada) a 1 (abierta hacia afuera)
        th=a*np.pi*.93;co=np.cos(th);si=np.sin(th);hh=h+44;im_=img if co>=0 else (np.float32(img[:,::-1])*[.90,.88,.86]).astype(np.uint8);sh_=.72+.28*abs(co) if co>=0 else .66+.36*abs(co);im_=np.clip(im_*sh_,0,255).astype(np.uint8);ww=max(3,int(hw*abs(co)));el=int(150*si);sr=np.float32([[0,0],[hw,0],[hw,hh],[0,hh]]);W2,H2=ww,hh+2*el
        far=(co>=0)==izq  # lado libre a la derecha
        ds=np.float32([[0,el],[ww,0],[ww,H2],[0,hh+el]]) if far else np.float32([[0,0],[ww,el],[ww,hh+el],[0,H2]]);o=cv2.warpPerspective(np.dstack((im_,np.full(im_.shape[:2],255,np.uint8))),cv2.getPerspectiveTransform(sr,ds),(W2,H2),flags=cv2.INTER_LINEAR);bx=X0 if izq else X0+w+44;x_=bx+(ww/2 if (co>=0)==izq else -ww/2);return Obj(o,x_,cy,0,1,None,1.2+7*si)
    def q(t):
        u=t/n;V=[]
        if t<t2:V=[(Obj(tapa(t),cx,cy),dict(alt=.4))]
        else:
            a=(t-t2)/(.30*n);f_=lambda z:suave(z) if z<1 else 1-.03*np.exp(-(z-1)*6)*np.sin((z-1)*14);V=[(solapa(LL,True,f_(a)),{}),(solapa(RR_,False,f_(a-.12)),{})]
        g_=ease((t-t2)/.7) if t>t2 else 0
        def L(F):
            if g_<=0:return F*.86
            R=np.exp(-((MS.xx-W/2)**2+(MS.yy-H*.52)**2)/np.float32(640**2));k=.86+.14*g_+R*.30*g_*(1.25-.5*min(1,(t-t2)/1.2));return F*cv2.merge((k*1.03,k*.99,k*.94))
        f=m.cuadro(t,(cx,cy-110+40*suave(u),.84+.24*suave((t-t2*.5)/(n-t2*.5)),2.6-4*u),V,luz=L).astype(np.float32)
        if g_>0:  # polvo de luz que sube
            D=np.zeros((H//2,W//2),np.float32)
            for x,y,v,r_,f0 in mo:cv2.circle(D,(int(((x+v[0]*t+8*np.sin(t+f0))%W)*4),int(((y+v[1]*t)%H)*4)),int(r_*4),float(max(0,np.sin(t*2.6+f0))*170*g_),-1,cv2.LINE_AA,3)
            D=cv2.resize(cv2.GaussianBlur(D,(0,0),1.3),(W,H));f+=cv2.merge((D,D*.86,D*.66))
        return ilue(pon(_velo(f,f=.56),t))
    E.append((n,q))
def emocion(s):
    f=mejor(s['foto']);a,b=CAM[f];n=s.get('b',4)*B;pon,_,tz=rotulo(s['txt'],1480,104,880,3);fx(0,'aire',.5)
    if tz:fx(.12,'trazo',.7)
    def q(t):
        u=t/n;fr=RL.toma(f,a,[b[0],b[1],b[2]*1.04],u,t+.3,1).astype(np.float32);x=W*(1.15-.7*u);k=np.exp(-(((MS.xx-x)*.8+(MS.yy-260)*.35)/330)**2)*(.55+.25*np.sin(t*2));fr+=cv2.merge((k*120,k*62,k*26));return pil(np.clip(pon(sombra(fr,760,1480,.72),t),0,255).astype(np.uint8))
    E.append((n,q))
