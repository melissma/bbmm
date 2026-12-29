"""Música propia de Arrebol, compuesta por código (sin canciones ajenas: no la pueden silenciar por derechos).
hacer(dur,B,estilo,sem,ev) -> audio estéreo int16 a 44100. B = segundos por tiempo. ev = [(segundo, tipo)]:
corte, tic (cuenta regresiva), caja (sale un precio), golpe (la gran revelación: antes hay un silencio corto), cierre (sello sonoro).
Estilos: funk (brasileño), palmas (pop con palmas), regueton, nocturno (Nocturno op. 9 n.º 2 de Chopin, dominio público, con ritmo suave)."""
import numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
SR=44100;ESTILOS=['funk','palmas','regueton','nocturno'];tt=lambda d:np.arange(int(d*SR))/SR;hz=lambda m:440*2**((m-69)/12)
def fil(x,a,b=None):
    s=butter(2,[a,b],'band',fs=SR,output='sos') if b and a else butter(2,b or a,'low' if b else 'high',fs=SR,output='sos');return sosfilt(s,x,axis=0)
def fin(x,ms=6):
    k=min(len(x),int(ms*SR/1000));x[-k:]*=np.linspace(1,0,k);return x
def hacer(dur,B,estilo,sem,ev):
    r=np.random.default_rng(sem);n=int(dur*SR);X={k:np.zeros((n+SR,2)) for k in('bat','bajo','mel','eco','fx')};pas=B/4
    def pon(c,t,s,v=1,pan=0):
        i=int(round(t*SR))
        if i<0:s=s[-i:];i=0
        m=min(len(s),n+SR-i)
        if m>0:X[c][i:i+m,0]+=s[:m]*v*min(1,1-pan);X[c][i:i+m,1]+=s[:m]*v*min(1,1+pan)
    ru=lambda d:r.normal(size=int(d*SR))
    # ── instrumentos ──
    z=tt(.34);bombo=np.tanh(1.7*np.sin(2*np.pi*(46*z+ (118/34)*(1-np.exp(-z*34))))*np.exp(-z*8.5))+.25*fil(ru(.34),2500)*np.exp(-z*260)
    z=tt(.24);palma=sum(np.where(z>=q,np.exp(-np.maximum(z-q,0)*(190 if q<.03 else 24)),0) for q in(0,.011,.022,.031))*fil(ru(.24),900,3800)*.9
    z=tt(.07);plato=fil(ru(.07),7500)*np.exp(-z*75);z=tt(.24);abierto=fil(ru(.24),6800)*np.exp(-z*17)
    z=tt(.2);caja=.6*np.sin(2*np.pi*(185*z+6*(1-np.exp(-z*40))))*np.exp(-z*26)+.8*fil(ru(.2),1500,7500)*np.exp(-z*24)
    def tom(f):z=tt(.2);return np.tanh(1.6*np.sin(2*np.pi*(f*z+f*.035*(1-np.exp(-z*30))))*np.exp(-z*15))
    def sub(m,d,suc=2.2):z=tt(d);f=hz(m);return fin(np.tanh(suc*(np.sin(2*np.pi*f*z+1.4*(1-np.exp(-z*45)))+.22*np.sin(4*np.pi*f*z))*np.exp(-z*2.2))*.8,14)
    def pluma(m,d=.45,br=9,des=.004):
        z=tt(d);f=hz(m);s=0
        for q in(-des,0,des):
            for h in range(1,br+1):
                if f*h<15000:s=s+np.sin(2*np.pi*f*(1+q)*h*z+h*q*900)/h*np.exp(-z*(3.4+2.6*h))
        return fin(s*np.minimum(1,z/.002)*.5)
    def cencerro(m,d=.3):
        z=tt(d);f=hz(m);sq=lambda a:sum(np.sin(2*np.pi*a*h*z)/h for h in(1,3,5,7) if a*h<16000);return fin(fil((sq(f)+.75*sq(f*1.4983))*(np.exp(-z*9)+.6*np.exp(-z*55)),350,7000)*.7)
    def voz(m,d=.2,vo='e',cae=0):
        z=tt(d);f=hz(m)*2**(-cae*z/d/12);fa=2*np.pi*np.cumsum(f*(1+.012*np.sin(2*np.pi*6*z)))/SR;F={'e':(520,1850,2550),'a':(830,1250,2600),'o':(470,880,2450)}[vo];s=0;f0=hz(m)
        for h in range(1,40):
            q=f0*h
            if q>9000:break
            s=s+np.sin(h*fa)*(sum(a*np.exp(-((q-c)/w)**2) for c,w,a in zip(F,(130,190,260),(1,.7,.4)))+.03)
        return fin(s*np.minimum(1,z/.012)*np.exp(-z*(2.2/d))*.75,20)
    def piano(m,d,v=1):
        z=tt(d+.5);f=hz(m);s=0
        for h in range(1,13):
            q=f*h*np.sqrt(1+.00035*h*h)
            if q<14000:s=s+(np.sin(2*np.pi*q*z)+.6*np.sin(2*np.pi*q*1.0007*z+h))*np.exp(-.36*v**-1*(h-1))*(.65*np.exp(-z*(1.5+.55*h)*(f/260)**.4)+.35*np.exp(-z*(.55+.16*h)))
        s=s+fil(ru(d+.5),300,2500)*np.exp(-z*120)*.18*v;k=int(d*SR);s[k:]*=np.exp(-tt(1)[:len(s)-k]*9);return fin(s*np.minimum(1,z/.002)*.42,30)
    def campana(m,d=1.1):z=tt(d);f=hz(m);return fin((np.sin(2*np.pi*f*z)+.5*np.sin(2*np.pi*f*2.76*z)*np.exp(-z*7)+.3*np.sin(2*np.pi*f*5.4*z)*np.exp(-z*14))*np.exp(-z*4.2)*.5,40)
    # ── mapa: dónde cae la revelación y qué se calla antes ──
    gol=sorted(t for t,k in ev if k=='golpe');tic=[t for t,k in ev if k=='tic'];cie=min([t for t,k in ev if k=='cierre'],default=dur-4*B)
    call=lambda t:any(g-1.0*B-1e-3<=t<g-1e-3 for g in gol);cue=lambda t:bool(tic) and t<max(tic)+2*B-1e-3;lleno=lambda t:not gol or t>=gol[0]-1e-3
    K=int(r.integers(0,5));tn=[0,2,-2,3,-3][K];np16=int(np.ceil(dur/pas));med=16*pas
    bombos=[]
    def dale(t,v=1):
        if t<dur-.02 and not call(t):pon('bat',t,bombo,.95*v);bombos.append(t)
    def g(c,t,s,v,pan=0):
        if t<dur-.02 and not call(t):pon(c,t,s,v,pan)
    esc=lambda t:t<cie-1e-3
    if estilo=='funk':
        raiz=45+tn;MOT=[[(0,0),(3,0),(6,7),(8,8),(10,7),(12,3),(14,5)],[(0,12),(2,12),(4,7),(6,12),(9,8),(12,7),(14,3)],[(0,0),(3,3),(6,0),(8,10),(11,8),(14,7)],[(0,7),(3,7),(6,12),(8,10),(10,8),(12,7),(14,5)]][sem%4]
        for i in range(np16):
            t=i*pas;s=i%16;c=(i//16)%4;tr=[0,0,-4,-2][c] if esc(t) else 0;dia=lambda q:q if q%12 in(0,2,3,5,7,8,10) else q-1
            if s in(0,8):dale(t)
            if s in(6,11) and lleno(t):dale(t,.6)
            if s in(3,6,10,12):g('bat',t,palma,.62)
            if s in(4,12):g('bat',t,caja,.3)
            if s in(2,5,9,13):g('bat',t,tom([150,190,130,215][(2,5,9,13).index(s)]),.34,.35 if s%2 else -.35)
            if s%2==0:g('bat',t,plato,.16,.2)
            if s in(0,3,6,10,12):g('bajo',t,sub(raiz-12+tr if s!=10 else raiz-12+tr+3,pas*2.6),.62 if lleno(t) else .5)
            for a,m in MOT:
                if a==s and not(cue(t) and s%4):
                    g('mel',t,cencerro(raiz+24+dia((0 if c<2 else tr)+m)),.5)
                    if lleno(t):g('mel',t,pluma(raiz+36+dia((0 if c<2 else tr)+m),.25,6),.17,.4)
            if s in(7,15) and esc(t):g('eco',t,voz(raiz+12+7,.15,'e',2),.5,-.3 if s==7 else .3)
            if s==14 and c%2:g('eco',t,voz(raiz+24,.2,'a',4),.42)
    elif estilo=='palmas':
        raiz=60+tn;AC=[[0,7,9,5],[5,7,9,0],[9,5,0,7]][sem%3];MA=[[(0,12),(2,14),(3,16),(6,16),(8,14),(11,12),(14,7)],[(0,16),(3,16),(6,19),(8,16),(10,14),(12,12),(14,14)],[(0,7),(2,12),(4,12),(6,14),(8,16),(11,14),(14,12)],[(0,19),(3,16),(6,14),(8,16),(11,12),(13,12),(14,14)]][(sem//3)%4]
        for i in range(np16):
            t=i*pas;s=i%16;c=(i//16)%4;a=AC[c] if esc(t) else 0;ter=4 if a in(0,5,7) else 3
            if s%4==0:dale(t,1 if lleno(t) or s%8==0 else .75)
            if s in(4,12):g('bat',t,palma,.85)
            if s in(7,15) and lleno(t):g('bat',t,palma,.42,.3)
            if s==14 and c%2:g('bat',t,palma,.5,-.3)
            if s%4==2:g('bat',t,abierto,.2)
            if s%2 and lleno(t):g('bat',t,plato,.12,.3)
            if s in(0,3,6,8,11,14):g('bajo',t,sub(raiz-24+a-(12 if a>7 else 0),pas*2,1.6),.5)
            if s in(2,6,10,14) or (s in(0,3) and lleno(t)):
                for q,pn in((0,-.5),(ter,0),(7,.5)):g('mel',t,pluma(raiz+a+q-(12 if a>6 else 0),.3,8,.007),.15,pn)
            if not cue(t):
                for u,m in MA:
                    if u==s:
                        m2=m if not(c==3 and s>=11) else m+5;g('mel',t,pluma(raiz+m2,.4,7,.005),.44);g('eco',t,voz(raiz+m2,.17,'a' if s%4 else 'o'),.23 if lleno(t) else .12)
            elif s%8==0:g('mel',t,pluma(raiz+12+7,.3,6),.35)
    elif estilo=='regueton':
        raiz=57+tn;AC=[[0,-4,3,-2],[0,3,-2,-4],[0,-2,-4,-5]][sem%3];ME=[[(0,12),(3,12),(6,15),(8,14),(11,12),(14,10)],[(0,7),(3,12),(6,12),(8,15),(10,14),(12,12),(14,7)],[(2,12),(3,14),(6,15),(10,19),(12,15),(14,14)],[(0,19),(3,15),(6,14),(8,15),(11,12),(14,12)]][(sem//3)%4]
        mar=lambda m,d=.4:(lambda z,f:fin((np.sin(2*np.pi*f*z)*np.exp(-z*8)+.35*np.sin(2*np.pi*f*3.93*z)*np.exp(-z*24)+.12*np.sin(2*np.pi*f*9.2*z)*np.exp(-z*60)),20))(tt(d),hz(m))
        for i in range(np16):
            t=i*pas;s=i%16;c=(i//16)%4;a=AC[c] if esc(t) else 0;may=a in(-4,3,-2)
            if s%4==0:dale(t)
            if s%8 in(3,6):g('bat',t,caja,.85);g('bat',t,palma,.3 if lleno(t) else .12)
            if s%2==0:g('bat',t,plato,.15,.25)
            if s==14:g('bat',t,abierto,.18)
            if s in(0,3,6,8,11,14):g('bajo',t,sub(raiz-24+a+(12 if raiz+a<56 else 0),pas*2.3,1.9),.56)
            if s in(2,3,6,10,11,14):
                for q,pn in((0,-.45),(4 if may else 3,.1),(7,.45)):g('mel',t,pluma(raiz+a+q,.22,6,.006),.13,pn)
            if not cue(t) or s%8==0:
                for u,m in ME:
                    if u==s:g('mel',t,mar(raiz+12+m),.42);g('mel',t+.012,pluma(raiz+12+m,.3,5),.16,.35)
            if s==15 and c%2==0:g('eco',t,voz(raiz+12,.16,'e',3),.4)
    else:
        # compás de 12: cada corchea dura 2B/3. Melodía y armonía de Chopin (1832).
        co=2*B/3;MI=63+[0,0,2,-1,1][K];M=[(0,4,16),(4,1,14),(5,1,16),(6,3,14),(9,2,12),(11,1,7),(12,2,16),(14,1,9),(15,2,21),(17,1,16),(18,3,19),(21,2,17),(23,1,16),(24,3,14),(27,2,16),(29,1,11),(30,3,12),(33,3,9),(36,1,7),(37,1,23),(38,1,21),(39,.5,19),(39.5,.5,17),(40,.5,16),(40.5,.5,17),(41,.5,9),(41.5,.5,11),(42,5,12),(47,1,7)]
        AR=[(0,(0,4,7)),(0,(0,4,7)),(7,(2,5,11)),(0,(0,4,7)),(9,(1,7,9)),(9,(1,7,9)),(2,(2,5,9)),(2,(2,5,9)),(7,(2,5,11)),(7,(2,5,11)),(0,(0,4,7)),(9,(0,4,9)),(7,(2,5,11)),(7,(2,5,11)),(0,(0,4,7)),(0,(0,4,7))]
        v=0
        while v*48*co<dur:
            for a,d,m in M:
                t=(v*48+a)*co
                if esc(t):g('mel',t,piano(MI+m,d*co,1.15),.62,.12);
                if esc(t) and lleno(t) and d>=2:g('eco',t,piano(MI+m+12,d*co,.7),.16,-.3)
            v+=1
        j=0
        while j*3*co<dur:
            t=j*3*co;ba,ac=AR[j%16]
            if esc(t):
                g('mel',t,piano(MI-24+(ba if ba<8 else ba-12)+0,co*2.6,.8),.42,-.2)
                for e in(1,2):
                    for q in ac:g('mel',t+e*co,piano(MI-12+q,co*.9,.55),.15,-.25)
            dale(t,.9);g('bajo',t,sub(MI-24+(ba if ba<6 else ba-12),B*1.3,1.3),.42);g('bat',t+B,palma,.5 if lleno(t) else .3);g('bat',t+B,caja,.22)
            for e in range(6):g('bat',t+e*co/2,plato,.13 if e%2 else .19,.3)
            if lleno(t):dale(t+5*co/2,.55)
            j+=1
    # ── psicología: tensión, silencio, premio y sello ──
    for t0 in gol:
        d=min(2*B,t0)
        if d>.2:z=tt(d);u=z/d;pon('fx',t0-d,fil(ru(d),600)[:len(z)]*u**3*.34);f=300*2**(2*u);pon('fx',t0-d,np.sin(2*np.pi*np.cumsum(f)/SR)*u**2*.10)
        z=tt(1.3);pon('fx',t0,fil(ru(1.3),3000)[:len(z)]*np.exp(-z*4)*.3);z=tt(.7);pon('fx',t0,np.tanh(2*np.sin(2*np.pi*(38*z+3.2*(1-np.exp(-z*18))))*np.exp(-z*5)),.6)
    base={'funk':81,'palmas':84,'regueton':81,'nocturno':87}[estilo]+(tn if estilo!='nocturno' else MI-63);me=estilo in('funk','regueton')
    for t0,k in ev:
        if k=='corte' and t0>.02:z=tt(.34);pon('fx',t0-.2,fil(ru(.34),1200,7000)[:len(z)]*np.sin(np.pi*z/z[-1])**3,.16)
        if k=='tic':j=tic.index(t0);pon('fx',t0,campana(base+[0,3 if me else 4,7][min(j,2)]-12,.5),.55);pon('fx',t0+B,campana(base+[0,3 if me else 4,7][min(j,2)]-12,.25),.22)
        if k in('caja','golpe') and k=='caja' or k=='golpe' and tic:pon('fx',t0+.03,campana(base+7,.5),.26,-.2);pon('fx',t0+.11,campana(base+12,.9),.34,.2)
        if k=='cierre':  # sello sonoro de Arrebol: las mismas 4 notas siempre
            for j,(q,m) in enumerate(((0,0),(.5,7),(1,3 if me else 4),(1.5,12))):pon('fx',t0+q*B,campana(base+m-12,1.2),.5,(-.3,.3,-.15,.15)[j]);pon('fx',t0+q*B,pluma(base+m-24,.5,6),.25)
    # el bajón de cada bombo (bombeo) y eco
    duck=np.ones(n+SR)
    for t0 in bombos:i=int(t0*SR);z=tt(.24);m=min(len(z),n+SR-i);duck[i:i+m]=np.minimum(duck[i:i+m],(.38+.62*(z/.24)**.8)[:m])
    X['bajo']*=(.45+.55*duck)[:,None];X['mel']*=(.55+.45*duck)[:,None]
    q=int(.75*B*SR);e=X['eco']+.25*X['mel'];y=np.zeros_like(e)
    for j,a in enumerate((.42,.2,.09),1):y[q*j:]+=e[:-q*j][:,::1 if j%2 else -1]*a
    z=tt(1.5);im=r.normal(size=(len(z),2))*np.exp(-z*(3.4 if estilo=='nocturno' else 5.5))[:,None];im=fil(im,350,6500);im/=np.sqrt((im**2).sum(0));env=.5*X['mel']+X['eco']+.6*X['fx']+.10*X['bat'];rev=fftconvolve(env,im,axes=0)[:n+SR]*(.24 if estilo=='nocturno' else .13)
    x=X['bat']*(.6 if estilo=='nocturno' else .85)+X['bajo']*.8+X['mel']*1.0+X['eco']*.8+X['fx']*.8+y*.5+rev
    for t0 in gol:  # medio tiempo de silencio casi total justo antes de la revelación
        a,b=int((t0-.5*B)*SR),int(t0*SR)
        if a>0:m=np.ones(b-a)*.12;k=min(len(m),700);m[:k]=np.linspace(1,.12,k);x[a:b]*=m[:,None]
    x=x[:n];x=butter_dc(x);gra=sosfilt(butter(2,150,'low',fs=SR,output='sos'),x,axis=0);x=x-.52*gra+.55*fil(x,900,None)+.75*fil(x,2600,None)  # mezcla para parlante de celular
    arm=np.tanh(4*gra/(np.abs(gra).max()+1e-9));x=x+.16*np.abs(x).max()*fil(arm,250,900)  # armónicos: el bajo se siente aunque el celular no lo reproduzca
    x=x/np.percentile(np.abs(x),99.5)*.75;x=np.tanh(x*1.2)/np.tanh(1.2);k=int(.012*SR);x[-k:]*=np.linspace(1,0,k)[:,None];return (x/np.abs(x).max()*.68*32767).astype('<i2')
def butter_dc(x):return sosfilt(butter(2,28,'high',fs=SR,output='sos'),x,axis=0)
