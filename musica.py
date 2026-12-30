"""Sonido de Arrebol. Música propia (sin canciones ajenas: no la pueden silenciar por derechos) tocada con instrumentos grabados
(guitarra, piano, acordeón, congas, marimba...) del banco TimGM6mb que trae el computador, más sonidos de objetos: papel, etiqueta, labial, raspadita.
hacer(dur,B,estilo,sem,ev,fx) -> audio estéreo int16 a 44100. B = segundos por tiempo.
ev = [(segundo, tipo)]: corte, tic (cuenta regresiva), caja (sale un precio), golpe (la gran revelación: antes hay un silencio corto), cierre (sello sonoro).
fx = [(segundo, objeto, fuerza)]: foto, papel, etiqueta, sello, trazo, lapiz, raspa (la fuerza es la duración), interruptor, toque, brocha, aire.
Estilos: guitarra (reguetón acústico), cumbia, palmas (pop), bossa, regueton (marimba), funk (brasileño), nocturno (Chopin, dominio público, con ritmo)."""
import ctypes,os,numpy as np
from scipy.signal import butter,sosfilt,fftconvolve,lfilter
SR=44100;ESTILOS=['guitarra','funk','cumbia','palmas','nocturno','regueton','bossa'];BPM={'guitarra':(104,106,108),'funk':(122,124,126),'cumbia':(106,108,110),'palmas':(120,122,124),'nocturno':(112,114,116),'regueton':(106,108,112),'bossa':(116,118,120)}
tt=lambda d:np.arange(int(d*SR))/SR;hz=lambda m:440*2**((m-69)/12);BANCO='/usr/share/sounds/sf2/TimGM6mb.sf2'
def fil(x,a,b=None):
    s=butter(2,[a,b],'band',fs=SR,output='sos') if b and a else butter(2,b or a,'low' if b else 'high',fs=SR,output='sos');return sosfilt(s,x,axis=0)
def fin(x,ms=6):
    k=min(len(x),int(ms*SR/1000));x[-k:]*=np.linspace(1,0,k);return x
class Banda:
    """toca notas con instrumentos grabados. Un canal por instrumento."""
    def __init__(s):s.n=[];s.p={}
    def nota(s,t,ins,m,d,v=90,pan=64):s.n.append((t,ins,int(m),max(d,.03),int(np.clip(v,1,127)),pan))
    def graba(s,n):
        F=ctypes.CDLL('libfluidsynth.so.3');V=ctypes.c_void_p
        for f in('new_fluid_settings','new_fluid_synth'):getattr(F,f).restype=V
        st=V(F.new_fluid_settings());F.fluid_settings_setnum(st,b'synth.sample-rate',ctypes.c_double(SR));F.fluid_settings_setnum(st,b'synth.gain',ctypes.c_double(.55));F.fluid_settings_setint(st,b'synth.reverb.active',0);F.fluid_settings_setint(st,b'synth.chorus.active',0);F.fluid_settings_setint(st,b'synth.polyphony',200);F.fluid_settings_setint(st,b'synth.midi-channels',32)
        y=V(F.new_fluid_synth(st))
        if F.fluid_synth_sfload(y,BANCO.encode(),1)<0:raise SystemExit('Falta el banco de instrumentos '+BANCO)
        F.fluid_synth_set_interp_method(y,-1,7);E=[];ca={}
        for t,i,m,d,v,pan in s.n:
            k=(i,pan)
            if k not in ca:
                c=len(ca);c+=c>=9;c+=c>=25;ca[k]=c
                if i>=1000:F.fluid_synth_set_channel_type(y,c,1);F.fluid_synth_program_select(y,c,1,128,i-1000)
                else:F.fluid_synth_program_select(y,c,1,0,i)
                F.fluid_synth_cc(y,c,10,pan)
            c=ca[k];a=max(0,int(t*SR));E.append((a,1,c,m,v));E.append((a+int(d*SR),0,c,m,0))
        E.sort();o=np.zeros((n,2),np.float32);q=0
        def corre(h):
            nonlocal q
            while q<h:
                k=min(h-q,8192);L=(ctypes.c_float*k)();R=(ctypes.c_float*k)();F.fluid_synth_write_float(y,k,L,0,1,R,0,1);o[q:q+k,0]=L;o[q:q+k,1]=R;q+=k
        for a,on,c,m,v in E:
            if a>=n:break
            corre(a);(F.fluid_synth_noteon(y,c,m,v) if on else F.fluid_synth_noteoff(y,c,m))
        corre(n);F.delete_fluid_synth(y);F.delete_fluid_settings(st);return o.astype(float)
# ── sonidos de objetos, hechos a partir de ruido y resonancias como las de las cosas de verdad ──
def reson(d,fs,qs,am,r,ex=.0015):
    x=r.normal(size=int(d*SR))*np.exp(-tt(d)/ex);y=0
    for f,q,a in zip(fs,qs,am):w=2*np.pi*f/SR;R=np.exp(-np.pi*f/q/SR);y=y+a*lfilter([1-R],[1,-2*R*np.cos(w),R*R],x)
    return y/(np.abs(y).max()+1e-9)
def crujido(d,r,den=260,lo=1500,hi=9000):
    n=int(d*SR);x=np.zeros(n);k=r.integers(0,n,max(3,int(den*d)));x[k]=r.normal(size=len(k))*r.uniform(.2,1,len(k))**2;x=lfilter([1],[1,-.72],x)+r.normal(size=n)*.035;y=fil(x,lo,hi);return y/(np.abs(y).max()+1e-9)
def objeto(n,r,f=1.):
    if n=='foto':  # foto impresa que cae sobre la mesa
        d=.42;z=tt(d);g=reson(d,[r.uniform(92,112),188,340,760],[5,6,6,5],[1,.7,.4,.25],r,.004)*.95;a=fil(r.normal(size=len(z)),900,7000)*np.exp(-z*95)*.55;s=g+a+crujido(d,r,200,1800)*np.exp(-z*16)*.20;pre=fil(r.normal(size=int(.12*SR)),500,3200)*np.linspace(0,1,int(.12*SR))**2*.09;return np.concatenate([pre,s]),-.12
    if n=='papel':
        d=r.uniform(.26,.36);z=tt(d);return crujido(d,r,520,1200,8500)*np.sin(np.pi*np.minimum(z/d*1.25,1))**.7*np.exp(-z*4)*.55+reson(d,[210,520],[4,5],[.5,.3],r,.003)*np.exp(-z*20)*.30,0
    if n=='etiqueta':  # cartón que golpea, rebota y el ojal metálico
        d=.5;o=np.zeros(int(d*SR))
        for q,a in((0,1),(.115,.38),(.19,.16)):
            s=reson(.12,[430*r.uniform(.95,1.05),980,2100],[7,8,9],[1,.6,.35],r,.0012)*a;i=int(q*SR);o[i:i+len(s)]+=s
        m=reson(.4,[4150,6230],[90,110],[.5,.4],r,.0008)*.16;o[:len(m)]+=m;return o*.75,0
    if n=='sello':d=.3;return reson(d,[78,150,420,1300],[4,5,6,6],[1,.8,.35,.2],r,.003)*.95+fil(r.normal(size=int(d*SR)),2000,9000)*np.exp(-tt(d)*160)*.25,0
    if n=='trazo':  # labial cremoso pasando sobre papel
        d=.46;z=tt(d);u=z/d;b=r.normal(size=len(z));e=np.sin(np.pi*np.clip(u*1.05,0,1))**.8*(1+.35*np.sin(2*np.pi*(23*z+3*u*u))+.25*fil(r.normal(size=len(z)),None or 5,40)/.03*.1);x=fil(b,420,1700)*1.1+fil(b,2300,6500)*.45*u;y=x*e;return y/(np.abs(y).max()+1e-9)*.50,0
    if n=='lapiz':
        o=np.zeros(int(.34*SR))
        for q,d in((0,.08),(.105,.17)):z=tt(d);s=fil(r.normal(size=len(z)),1500,5200)*np.sin(np.pi*z/d)**.6*(1+.5*np.sin(2*np.pi*64*z));i=int(q*SR);o[i:i+len(s)]+=s
        return o/np.abs(o).max()*.42,0
    if n=='raspa':  # moneda raspando
        d=f;z=tt(d);N=9;u=z/d*N;v=np.abs(np.sin(np.pi*u))**.45;b=r.normal(size=len(z));y=(fil(b,2600,9500)*.8+fil(b,900,2300)*.55)*v*(1+.45*np.sign(np.sin(2*np.pi*np.cumsum(150+60*v)/SR)));y+=crujido(d,r,900,2500,11000)*.5*v;return fin(y/np.abs(y).max()*.62,20),0
    if n=='interruptor':
        o=np.zeros(int(.3*SR))
        for q,a in((0,.6),(.045,1)):s=reson(.2,[310,1450,2900,5200],[8,18,24,20],[.8,1,.7,.4],r,.0006)*a;i=int(q*SR);o[i:i+len(s)]+=s
        return o*.8,0
    if n=='toque':d=.18;return reson(d,[240,620,1900],[5,7,9],[1,.6,.3],r,.0015)*.6,0
    if n=='brocha':d=.5;z=tt(d);return fil(r.normal(size=len(z)),1800,8000)*np.sin(np.pi*z/d)**1.5*.10*(1+.4*np.sin(2*np.pi*9*z)),0
    if n=='timbre':  # ding, dong
        o=np.zeros(int(1.7*SR))
        for q,f0 in((0,659.3),(.42,523.3)):
            z=tt(1.25);s=sum(A*np.sin(2*np.pi*f0*h*z+h)*np.exp(-z*k) for h,A,k in((1,1,2.6),(2.01,.45,4.2),(3.02,.28,6.5),(5.4,.14,11),(8.1,.07,18)))*np.minimum(1,z/.002);i=int(q*SR);o[i:i+len(s)]+=s
        return o/np.abs(o).max()*.55,0
    if n=='puerta':  # chapa que gira y madera
        o=np.zeros(int(.75*SR))
        for q,s in((0,reson(.12,[900,2300,3900],[12,18,20],[1,.7,.4],r,.0008)*.45),(.10,reson(.16,[260,1250,2800],[6,14,18],[1,.6,.4],r,.0015)*.7),(.16,fil(r.normal(size=int(.5*SR)),180,900)*np.sin(np.pi*tt(.5)/.5)**2*.16*(1+.6*np.sin(2*np.pi*np.cumsum(38+30*tt(.5))/SR)))):i=int(q*SR);o[i:i+len(s)]+=s
        return o,0
    if n=='caja':  # caja que se apoya en el piso
        d=.55;z=tt(d);return reson(d,[68,118,205,390],[4,5,6,6],[1,.9,.5,.25],r,.006)*1.1+crujido(d,r,160,500,4200)*np.exp(-z*13)*.22,0
    if n=='cinta':  # cinta que se despega
        d=.5;z=tt(d);u=z/d;b=fil(r.normal(size=len(z)),1300,8500);return fin(b/np.abs(b).max()*(.35+.65*(np.sin(2*np.pi*np.cumsum(90+190*u)/SR)>.2))*np.minimum(1,u*8)*(.55+.45*u)*.55,25),0
    if n=='carton':  # solapas
        d=.45;z=tt(d);return crujido(d,r,340,250,3600)*np.sin(np.pi*np.minimum(z/d*1.4,1))**.6*np.exp(-z*3.5)*.60+reson(d,[150,330],[4,5],[1,.5],r,.006)*.35,0
    if n=='brillo':z=tt(1.3);return fin(sum(np.sin(2*np.pi*f0*z)*np.exp(-z*k)*np.where(z>q,1,0)*.1 for f0,k,q in((2093,3.2,0),(2637,3.4,.05),(3136,3.8,.10),(4186,4.4,.16))),40),0
    if n=='tecla':d=.09;return reson(d,[420,1500,3300],[6,9,10],[.8,1,.4],r,.0007)*.42,0
    if n=='envia':  # el mensaje sale
        d=.34;z=tt(d);f0=520+900*(z/d)**.6;return fin(np.sin(2*np.pi*np.cumsum(f0)/SR)*np.sin(np.pi*z/d)**1.3*.30+fil(r.normal(size=len(z)),1500,7000)*np.sin(np.pi*z/d)**2*.10,20),0
    d=.42;z=tt(d);u=z/d;b=r.normal(size=len(z));e=np.sin(np.pi*u**.75)**2.4;return (fil(b,260,900)*(1-u)*1.1+fil(b,900,3600)*np.sin(np.pi*u)+fil(b,3600,9000)*u*.5)*e*.24,-.20  # aire
def hacer(dur,B,estilo,sem,ev,fx=()):
    r=np.random.default_rng(sem+17);n=int(dur*SR);X={k:np.zeros((n+SR,2)) for k in('bat','bajo','eco','fx','obj')};pas=B/4;BA={k:Banda() for k in('mel','per','lin')};hum=lambda a=.004:float(r.normal(0,a))
    def pon(c,t,s,v=1,pan=0):
        i=int(round(t*SR))
        if i<0:s=s[-i:];i=0
        m=min(len(s),n+SR-i)
        if m>0:X[c][i:i+m,0]+=s[:m]*v*min(1,1-pan);X[c][i:i+m,1]+=s[:m]*v*min(1,1+pan)
    ru=lambda d:r.normal(size=int(d*SR));z=tt(.34);bombo=np.tanh(1.6*np.sin(2*np.pi*(47*z+(105/36)*(1-np.exp(-z*36))))*np.exp(-z*9))+.16*fil(ru(.34),1800)*np.exp(-z*280)
    def sub(m,d,suc=1.5):z=tt(d);f=hz(m);return fin(np.tanh(suc*(np.sin(2*np.pi*f*z+.9*(1-np.exp(-z*45)))+.25*np.sin(4*np.pi*f*z))*np.exp(-z*2))*.7*np.minimum(1,z/.004),18)
    def cencerro(m,d=.3):z=tt(d);f=hz(m);sq=lambda a:sum(np.sin(2*np.pi*a*h*z)/h for h in(1,3,5,7) if a*h<16000);return fin(fil((sq(f)+.75*sq(f*1.4983))*(np.exp(-z*9)+.6*np.exp(-z*55)),350,6000)*.55)
    gol=sorted(t for t,k in ev if k=='golpe');tic=[t for t,k in ev if k=='tic'];cie=min([t for t,k in ev if k=='cierre'],default=dur-4*B);call=lambda t:any(q-1.0*B-1e-3<=t<q-1e-3 for q in gol);cue=lambda t:bool(tic) and t<max(tic)+2*B-1e-3;lleno=lambda t:not gol or t>=gol[0]-1e-3;esc=lambda t:t<cie-1e-3;bombos=[]
    def dale(t,v=1):
        if t<dur-.02 and not call(t):pon('bat',t,bombo,.8*v);bombos.append(t)
    def baj(t,m,d,v=.6):
        if t<dur-.02 and not call(t):pon('bajo',t,sub(m,d),v)
    def g(b,t,ins,m,d,v,pan=64):
        if t<dur-.02 and not call(t):BA[b].nota(max(0,t+hum()),ins,m,d,v*float(r.normal(1,.07)),pan)
    def per(t,m,v,pan=64,kit=0):g('per',t,1000+kit,m,.25,v,pan)
    def rasg(t,ns,d,v,ins=24,arr=0,pan=50):  # rasgueo: las cuerdas no suenan todas a la vez
        for j,m in enumerate(ns if not arr else ns[::-1]):g('mel',t+j*.011,ins,m,d,v*(1-.05*j),pan)
    K=int(r.integers(0,5));tn=[0,2,-2,3,-3][K];np16=int(np.ceil(dur/pas));TRI={'m':(0,3,7),'M':(0,4,7),'7':(0,4,10),'m7':(0,3,7,10),'M7':(0,4,7,11)}
    base=81+tn
    if estilo=='guitarra':
        ra=57+tn;AC=[[(0,'m'),(-4,'M'),(3,'M'),(-2,'M')],[(0,'m'),(5,'m'),(-2,'M'),(3,'M')],[(-4,'M'),(-2,'M'),(0,'m'),(0,'m')]][sem%3];ME=[[(0,12),(3,12),(6,15),(8,14),(11,12),(14,10)],[(0,7),(3,12),(6,12),(8,15),(10,14),(12,12)],[(2,12),(3,14),(6,15),(10,19),(12,15),(14,14)],[(0,19),(3,15),(6,14),(8,15),(11,12),(14,12)]][(sem//3)%4]
        for i in range(np16):
            t=i*pas;s=i%16;c=(i//16)%4;a,q=AC[c] if esc(t) else (0,'m');rz=ra+a;rz+=12 if rz<52 else 0;tr=[rz+x for x in TRI[q]]
            if s%4==0:dale(t,.85 if lleno(t) or s%8==0 else .55)
            if s%8 in(3,6):per(t,37,92 if lleno(t) else 60);per(t,39,46 if lleno(t) else 20,72)
            per(t,70,(52,24,40,28)[s%4],88)
            if s in(6,7,14) and lleno(t):per(t,(64,63,62)[(6,7,14).index(s)],58,40)
            if s in(0,8):g('mel',t,24,rz-12+(7 if s==8 else 0),B*1.6,86,58)
            if s in(2,3,5,6,10,11,13,14):g('mel',t,24,(tr+[tr[0]+12])[(2,3,5,6,10,11,13,14).index(s)*3%4],B*1.1,66,52)
            if s in(0,6,8,14):baj(t,rz-24+(12 if rz<60 else 0),pas*3,.5)
            if not cue(t):
                for u,m in ME:
                    if u==s:g('lin',t,24,ra+m,B*.9,98,76);(lleno(t) and g('lin',t,78,ra+m+12,B*.55,44,70))
    elif estilo=='cumbia':
        ra=57+tn;AC=[(0,'m'),(0,'m'),(-5,'7'),(0,'m')] if sem%2 else [(0,'m'),(5,'m'),(-5,'7'),(0,'m')];ME=[[[(0,12),(2,15),(4,19),(8,17),(10,15),(12,14)],[(0,15),(4,12),(8,12),(10,14),(12,15)],[(0,14),(2,11),(4,14),(8,17),(10,14),(12,11)],[(0,12),(4,15),(6,14),(8,12)]],[[(2,19),(3,19),(6,17),(8,15),(12,12)],[(2,17),(3,17),(6,15),(8,14),(12,12)],[(2,14),(3,14),(6,17),(8,14),(12,11)],[(0,12),(3,12),(6,15),(8,19)]]][(sem//2)%2]
        for i in range(np16):
            t=i*pas;s=i%16;c=(i//16)%4;a,q=AC[c] if esc(t) else (0,'m');rz=ra+a;b4=s%4
            if b4==0:per(t,74,64,88)
            if b4 in(2,3):per(t,73,58 if b4==2 else 44,88)
            if s in(0,8):dale(t,.8)
            if b4==0 and lleno(t):per(t,56,40,44)
            if b4==2:per(t,63,66,40);rasg(t,[rz+12+x if rz+12+x<74 else rz+x for x in TRI[q]],pas*.9,60,24,0,56)
            if s in(6,7,14,15):per(t,64,62 if s%2==0 else 46,46)
            if s in(4,12) and lleno(t):per(t,39,56,70)
            if s in(0,8,12):m=rz-12+{0:0,8:TRI[q][1],12:7}[s];g('mel',t,33,m-(12 if m>50 else 0),B*.85,94);baj(t,m-(12 if m>45 else 0),B*.6,.34)
            if not cue(t):
                for u,m in ME[c if esc(t) else 3]:
                    if u==s:g('lin',t,21,ra+m,B*(.8 if s in(4,8) else .42),84,72);(lleno(t) and g('lin',t,21,ra+m-(4 if q=='7' else 3 if (m%12) in(3,10) else 5) ,B*.4,40,60) if False else None)
    elif estilo=='bossa':
        ra=60+tn;AC=[[(2,'m7'),(-5,'7'),(0,'M7'),(-3,'7')],[(0,'M7'),(-3,'m7'),(2,'m7'),(-5,'7')]][sem%2];ME=[[[(0,17),(3,16),(6,14),(8,12)],[(0,14),(4,11),(8,9),(12,11)],[(0,12),(3,16),(6,19),(10,16)],[(0,13),(6,16),(8,19)]],[[(2,16),(4,19),(8,23),(12,19)],[(0,16),(6,12),(8,14),(12,16)],[(0,17),(4,14),(8,12),(12,9)],[(0,11),(4,14),(8,17),(12,16)]]][(sem//2)%2]
        for i in range(np16):
            t=i*pas;s=i%16;c=(i//16)%4;a,q=AC[c] if esc(t) else (0,'M7');rz=ra+a;vo=[x+(12 if x<57 else 0) for x in(rz+y-12 for y in TRI[q])]
            if s in(0,3,6,10,13):rasg(t,sorted(vo),pas*2.2,64,24,0,48)
            if s in(0,6,8,14):m=rz-24+(7 if s in(6,8) else 0);m+=12 if m<33 else 0;g('mel',t,32,m,B*.8,88);s in(0,8) and baj(t,m,B*.7,.30)
            if s in(0,3,6,10,12):per(t,37,62 if lleno(t) else 40,72,40)
            per(t,70,(44,20,32,22)[s%4],90)
            if s in(0,8):dale(t,.5)
            if s in(4,12) and lleno(t):per(t,39,58,60)
            if not cue(t):
                for u,m in ME[c if esc(t) else 2]:
                    if u==s:g('lin',t,73,ra+m,B*1.2,74,74);(lleno(t) and g('lin',t,11,ra+m,B*1.5,48,46))
    elif estilo=='funk':
        ra=45+tn;MOT=[[(0,0),(3,0),(6,7),(8,8),(10,7),(12,3),(14,5)],[(0,12),(2,12),(4,7),(6,12),(9,8),(12,7),(14,3)],[(0,0),(3,3),(6,0),(8,10),(11,8),(14,7)],[(0,7),(3,7),(6,12),(8,10),(10,8),(12,7),(14,5)]][sem%4]
        for i in range(np16):
            t=i*pas;s=i%16;c=(i//16)%4;tr=[0,0,-4,-2][c] if esc(t) else 0;dia=lambda q:q if q%12 in(0,2,3,5,7,8,10) else q-1
            if s in(0,8):dale(t)
            if s in(6,11) and lleno(t):dale(t,.6)
            if s in(3,6,10,12):per(t,39,92 if lleno(t) else 66);per(t,38,34,60)
            if s in(2,5,9,13):per(t,(63,64,62,63)[(2,5,9,13).index(s)],76,(36,92)[s%2])
            if s in(1,7,15):per(t,64,40,40)
            if s%2==0:per(t,42,38,84)
            if s in(0,3,6,10,12):baj(t,ra-12+tr+(3 if s==10 else 0),pas*2.6,.62 if lleno(t) else .48)
            for a,m in MOT:
                if a==s and not(cue(t) and s%4):
                    m2=dia((0 if c<2 else tr)+m)
                    if t<dur-.02 and not call(t):pon('eco',t,cencerro(ra+24+m2),.30)
                    g('lin',t,114,ra+24+m2,B*.5,74,74)
                    if lleno(t) and s in(0,6,8,12):g('lin',t,61,ra+12+m2,pas*1.2,70,50)
    elif estilo=='palmas':
        ra=60+tn;AC=[[0,7,9,5],[5,7,9,0],[9,5,0,7]][sem%3];MA=[[(0,12),(2,14),(3,16),(6,16),(8,14),(11,12),(14,7)],[(0,16),(3,16),(6,19),(8,16),(10,14),(12,12),(14,14)],[(0,7),(2,12),(4,12),(6,14),(8,16),(11,14),(14,12)],[(0,19),(3,16),(6,14),(8,16),(11,12),(13,12),(14,14)]][(sem//3)%4]
        for i in range(np16):
            t=i*pas;s=i%16;c=(i//16)%4;a=AC[c] if esc(t) else 0;q='M' if a in(0,5,7) else 'm';rz=ra+a-(12 if a>6 else 0)
            if s%4==0:dale(t,.9 if lleno(t) or s%8==0 else .6)
            if s in(4,12):per(t,39,112);per(t,54,58,84)
            if s in(7,15) and lleno(t):per(t,39,54,80)
            if s%4==2:per(t,54,48,84);per(t,42,34,44)
            if s in(0,3,6,8,11,14):m=ra-24+a-(12 if a>7 else 0);g('mel',t,33,m,pas*1.8,88);baj(t,m,pas*1.8,.30)
            if s in(0,6,12) or (s in(3,10) and lleno(t)):
                for j,x in enumerate(TRI[q]):g('mel',t+j*.004,0,rz+x,B*.9,74,46+j*14)
            if s in(2,10) and lleno(t):rasg(t,[rz+x for x in TRI[q]],pas,46,25,1,92)
            if not cue(t):
                for u,m in MA:
                    if u==s:m2=m if not(c==3 and s>=11) else m+5;g('lin',t,0,ra+m2,B*.7,96,72);g('lin',t,11,ra+m2,B*.9,56,56);(lleno(t) and g('lin',t,78,ra+m2+12,B*.45,36,64))
    elif estilo=='regueton':
        ra=57+tn;AC=[[0,-4,3,-2],[0,3,-2,-4],[0,-2,-4,-5]][sem%3];ME=[[(0,12),(3,12),(6,15),(8,14),(11,12),(14,10)],[(0,7),(3,12),(6,12),(8,15),(10,14),(12,12),(14,7)],[(2,12),(3,14),(6,15),(10,19),(12,15),(14,14)],[(0,19),(3,15),(6,14),(8,15),(11,12),(14,12)]][(sem//3)%4]
        for i in range(np16):
            t=i*pas;s=i%16;c=(i//16)%4;a=AC[c] if esc(t) else 0;q='M' if a in(-4,3,-2) else 'm'
            if s%4==0:dale(t)
            if s%8 in(3,6):per(t,40,98);per(t,37,80);per(t,39,46 if lleno(t) else 18,74)
            if s%2==0:per(t,42,36,86)
            per(t,70,(36,16,28,18)[s%4],40)
            if s in(7,14,15) and lleno(t):per(t,65 if s==7 else 66,56,44)
            if s in(0,3,6,8,11,14):baj(t,ra-24+a+(12 if ra+a<56 else 0),pas*2.3,.55)
            if s in(2,3,6,10,11,14):
                for j,x in enumerate(TRI[q]):g('mel',t,24,ra+a+x,pas*1.3,50,(36,64,92)[j])
            if s==0 and lleno(t):
                for x in TRI[q]:g('mel',t,48,ra+a+x,B*3.8,34)
            if not cue(t) or s%8==0:
                for u,m in ME:
                    if u==s:g('lin',t,12,ra+12+m,B*.8,100,70);g('lin',t+.01,108,ra+m,B*.6,60,54)
    else:
        co=2*B/3;MI=63+[0,0,2,-1,1][K];base=87+MI-63;M=[(0,4,16),(4,1,14),(5,1,16),(6,3,14),(9,2,12),(11,1,7),(12,2,16),(14,1,9),(15,2,21),(17,1,16),(18,3,19),(21,2,17),(23,1,16),(24,3,14),(27,2,16),(29,1,11),(30,3,12),(33,3,9),(36,1,7),(37,1,23),(38,1,21),(39,.5,19),(39.5,.5,17),(40,.5,16),(40.5,.5,17),(41,.5,9),(41.5,.5,11),(42,5,12),(47,1,7)]
        AR=[(0,(0,4,7)),(0,(0,4,7)),(7,(2,5,11)),(0,(0,4,7)),(9,(1,7,9)),(9,(1,7,9)),(2,(2,5,9)),(2,(2,5,9)),(7,(2,5,11)),(7,(2,5,11)),(0,(0,4,7)),(9,(0,4,9)),(7,(2,5,11)),(7,(2,5,11)),(0,(0,4,7)),(0,(0,4,7))];v=0
        while v*48*co<dur:
            for a,d,m in M:
                t=(v*48+a)*co
                if esc(t):g('lin',t,0,MI+m,d*co*1.08,92 if d>=2 else 80,70)
                if esc(t) and lleno(t) and d>=2:g('lin',t,40,MI+m,d*co,46,46)
            v+=1
        j=0
        while j*3*co<dur:
            t=j*3*co;ba,ac=AR[j%16]
            if esc(t):
                g('mel',t,0,MI-24+(ba if ba<8 else ba-12),co*2.7,72,54)
                for e in(1,2):
                    for q in ac:g('mel',t+e*co,0,MI-12+q,co*.95,46,54)
                if lleno(t):
                    for q in ac:g('mel',t,48,MI+q,co*2.9,34)
            dale(t,.75);baj(t,MI-24+(ba if ba<6 else ba-12),B*1.3,.34);per(t+B,39,72 if lleno(t) else 44);per(t+B,37,60,72,40)
            for e in range(6):per(t+e*co/2,70,(40,18)[e%2],88)
            if lleno(t):dale(t+5*co/2,.4)
            j+=1
    # ── tensión, silencio, premio y sello ──
    me=estilo in('guitarra','cumbia','funk','regueton');FB=Banda();CA=14 if False else 9
    for t0 in gol:
        d=min(2*B,t0)
        if d>.2:z=tt(d);u=z/d;pon('fx',t0-d,fil(ru(d),700)[:len(z)]*u**3*.20)
        FB.nota(t0,1000,49,1.4,84);FB.nota(t0,1000,55,.8,50,84);z=tt(.7);pon('fx',t0,np.tanh(1.8*np.sin(2*np.pi*(40*z+3*(1-np.exp(-z*18))))*np.exp(-z*5.5)),.5)
    for t0,k in ev:
        if k=='tic':j=min(tic.index(t0),2);m=base-12+[0,3 if me else 4,7][j];FB.nota(t0,12,m,.5,96);FB.nota(t0,11,m,.8,58);FB.nota(t0+B,1000,75,.2,58,74)
        if k=='caja' or k=='golpe' and tic:FB.nota(t0+.05,9,base+7,.4,62,54);FB.nota(t0+.13,9,base+12,.9,74,74);FB.nota(t0+.05,1000,81,.6,30,84)
        if k=='cierre':  # sello sonoro de Arrebol: las mismas 4 notas siempre
            for j,(q,m) in enumerate(((0,0),(.5,7),(1,3 if me else 4),(1.5,12))):FB.nota(t0+q*B,9,base+m,1.4,82,(44,84,54,74)[j]);FB.nota(t0+q*B,0,base+m-12,1.6,74);FB.nota(t0+q*B,24,base+m-24,1.2,64)
    for t0,o,v in fx:
        s,dt=objeto(o,r,v if o=='raspa' else 1.);pon('obj',t0+dt,s,.85 if o=='raspa' else min(v,1.2),float(r.uniform(-.22,.22)))
    N=n+SR;mel=BA['mel'].graba(N);lin=BA['lin'].graba(N);bat=BA['per'].graba(N);sel=FB.graba(N);nor=lambda x,a:x/(np.percentile(np.abs(x),99.7)+1e-6)*a
    mel=nor(mel,.30);lin=nor(lin,.36);bat=nor(bat,.42);X['fx']+=nor(sel,.40) if len(FB.n) else 0;mel=fil(mel,110);lin=fil(lin,160)
    duck=np.ones(N)
    for t0 in bombos:i=int(t0*SR);z=tt(.22);m=min(len(z),N-i);duck[i:i+m]=np.minimum(duck[i:i+m],(.45+.55*(z/.22)**.8)[:m])
    X['bajo']*=(.4+.6*duck)[:,None];mel*=(.7+.3*duck)[:,None]
    q=int(.75*B*SR);e=X['eco']+.5*lin;y=np.zeros_like(e)
    for j,a in enumerate((.30,.13,.05),1):
        if q*j<N:y[q*j:]+=fil(e,300,5000)[:-q*j][:,::1 if j%2 else -1]*a
    def sala(d,ca,lo,hi):z=tt(d);im=r.normal(size=(len(z),2))*np.exp(-z*ca)[:,None];im[:int(.008*SR)]*=.2;im=fil(im,lo,hi);return im/np.sqrt((im**2).sum(0))
    rev=fftconvolve(.7*lin+.45*mel+X['eco']+.7*X['fx']+.16*bat,sala(1.5,4.2,300,6500),axes=0)[:N]*.16;cu=fftconvolve(X['obj'],sala(.35,17,250,7500),axes=0)[:N]*.20  # los objetos suenan en un cuarto
    mus=X['bat']*.62+X['bajo']*.62+bat*.95+mel+lin*1.05+X['eco']*.55+X['fx']*.75+y*.5+rev
    for t0 in gol:
        a,b=int((t0-.5*B)*SR),int(t0*SR)
        if a>0:m=np.ones(b-a)*.10;k=min(len(m),900);m[:k]=np.linspace(1,.10,k);mus[a:b]*=m[:,None]
    env=np.abs(X['obj']).max(1);k=int(.05*SR);env=np.convolve(env,np.ones(k)/k,'same');mus*=(1-.38*np.clip(env*5,0,1))[:,None]  # la música baja un poco cuando suena un objeto
    x=(mus+.95*(X['obj']+cu))[:n];x=fil(x,32);gra=fil(x,None,120);x=x-.25*gra+.22*fil(x,3000);x=x+.10*np.tanh(3*gra/(np.abs(gra).max()+1e-9))*0+.10*np.abs(x).max()*fil(np.tanh(4*gra/(np.abs(gra).max()+1e-9)),240,900)
    return maestro(x)
def sonoridad(x):
    y=sosfilt(np.array([[1.5308,-2.6509,1.1690,1,-1.6636,.7125]]),x,axis=0);y=sosfilt(butter(2,38,'high',fs=SR,output='sos'),y,axis=0);b=int(.4*SR);p=np.array([(y[i:i+b]**2).mean(0).sum() for i in range(0,max(1,len(y)-b),b//4)]);l=-.691+10*np.log10(p+1e-12);p=p[l>-70];l=l[l>-70];g=-.691+10*np.log10(p.mean())-10;return -.691+10*np.log10(p[l>g].mean())
def maestro(x,meta=-14.,techo=.86):
    """volumen parejo de redes (-14 LUFS) con limitador suave, sin saturar"""
    for _ in range(4):
        x=x*10**((meta-sonoridad(x))/20);p=np.abs(x).max(1);k=int(.004*SR)
        from scipy.ndimage import maximum_filter1d,uniform_filter1d
        h=np.minimum(1,techo/np.maximum(maximum_filter1d(p,2*k+1),1e-9));a=np.exp(-1/(.09*SR));h2=1-lfilter([1-a],[1,-a],1-h);h=uniform_filter1d(np.minimum(h,h2),k);x=x*h[:,None]
        if abs(sonoridad(x)-meta)<.4:break
    x=np.clip(x,-techo-.04,techo+.04);k=int(.02*SR);x[-k:]*=np.linspace(1,0,k)[:,None];return (x*32767).astype('<i2')
