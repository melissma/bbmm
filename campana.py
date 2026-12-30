#!/usr/bin/env python3
"""Campaña de la tienda (30 de diciembre de 2026, pedida por Miguel Ángel): cada video cuenta lo fácil que es comprar en Arrebol y la emoción
de que llegue a la casa. Toma el guion de siempre (qué productos lleva) y lo vuelve historia: emoción, producto con precio, la página real en el celular,
el timbre y la caja. historia(nombre, guion, i) -> (guion, texto). fabrica.py la usa sola para los videos nuevos.
Uso para rehacer lo pendiente: python3 campana.py 2026-12-30T16:00   (desde esa hora del calendario; cambia guion y texto, borra el .mp4)
Solo se dice lo que la página cumple: foto real y existencias por WhatsApp, valor del envío antes de pagar, pago por Nequi, cambio si llega dañado.
Nunca: días de entrega, envío gratis, descuentos ni opiniones de clientas inventadas."""
import json,os,random,re,sys
A=os.path.dirname(os.path.abspath(__file__));WEB='arrebol-maquillaje.netlify.app';ILU='Fotos ilustrativas.'
P={p['id']:p for p in json.load(open(A+'/catalogo.json',encoding='utf8'))['productos'] if not p.get('ag') and not p.get('off') and p['p']}
plata=lambda n:'$'+f'{n:,}'.replace(',','.');nom=lambda p:p['n'].split(',')[0]
BPM={'guitarra':(104,106,108),'funk':(122,124,126),'cumbia':(106,108,110),'palmas':(120,122,124),'nocturno':(112,114,116),'regueton':(106,108,112),'bossa':(116,118,120)}
MUS=['guitarra','palmas','bossa','cumbia','nocturno','regueton','funk'];MESAS=['lino','saten_vino','marmol','madera','lino_rosa','madera_clara','saten_rosa']
ROSTROS=['f-cara','f-rizos','f-artista','f-boca','r-morado','f-liner','r-gloss','f-borla','r-mascara','f-ojo','r-labios','f-carro']
G=dict(
 consentir=['Hoy te toca consentirte','Este gusto es solo para ti','Un ratico para ti también cuenta','Te cuidas todo el año. Hoy te consientes','Lo pediste para ti y se siente rico','Regálate algo que te haga sonreír','Ese antojo bonito que mereces','Cinco minutos frente al espejo, solo tuyos','Para la mujer que casi nunca se compra nada','Arreglarte también es quererte'],
 casa=['Lo escoges en la cama y te llega a la puerta','Sin filas, sin trancón, sin salir','Tu tienda de maquillaje cabe en el celular','Pide en pijama. Nadie se entera','La tienda te visita a ti','De tu celular a tu puerta','Compra mientras se hace el tinto','Tú quédate en la casa. Nosotros lo enviamos','El centro comercial más corto: tu sofá','Pedir maquillaje debería ser así de fácil'],
 timbre=['Ese timbre es para ti','¿Quién toca? Tu maquillaje','El mejor sonido del día: el timbre','Alguien toca y tú ya sabes qué es','Cuando suena la puerta y es tu pedido','Hoy sí contestas la puerta corriendo'],
 kit=['Tu bolsa lista por {t}','Mira todo lo que cabe en {t}','Un paquete para ti por {t}','Abre la puerta: {n} productos por {t}','{n} antojos, una sola caja: {t}','Que te llegue todo junto por {t}','{n} cositas ricas en tu puerta por {t}','Escoge, pide y destapa: {t}','Así se ve consentirte con {t}'],
 marca=['{b} en la puerta de tu casa','Un paquete {b} por {t}','Pide {b} sin salir de la casa','{b} de tu celular a tu tocador','Tres de {b} en la misma caja','La caja {b} que quieres destapar'],
 regalo=['Una caja que dice te quiero','Haz que le suene el timbre','Sorpréndela sin salir de la casa','Un regalo que llega hasta su puerta','Para esa amiga que te escucha siempre','Dile gracias con algo bonito'],
 cerca=['Imagina destapar esto en tu casa','Míralo cerquita. Ahora imagínalo tuyo','Esta textura quiere vivir en tu tocador','Primero te enamora. Después lo pides','Casi lo puedes tocar','Lo que ves aquí te puede llegar a la casa','Hay antojos que se piden con un toque','Así de cerca lo vas a tener'],
 adivina=['¿Cuánto cuesta este gusto?','¿Cuánto vale consentirte así?','Adivina y pídelo desde el celular','Di tu precio. Luego lo pides','¿Más barato de lo que crees?','¿Cuánto pagarías por recibir esto?','Tu primer número es el que vale','¿Cuánto vale este antojo?','¿Cuánto cuesta que te llegue esto?','Piensa un número. ¿Listo?','¿Lo pedirías por este precio?','Tres segundos para adivinar','¿Le atinas y lo pides?','Un antojo, un precio: ¿cuál?','¿Caro o barato? Dilo antes del cero','¿Cuánto vale estrenar esto?','Ponle precio a este gusto'],
 elige=['Dos cajas, un timbre: ¿A o B?','¿Cuál quieres que te llegue?','Solo cabe uno en la caja: ¿A o B?','Abre la puerta: ¿A o B?','¿Cuál pides primero: A o B?','Tu bolsa tiene un puesto: ¿A o B?','Si hoy te llegara uno, ¿cuál?'],
 voto=['¿Cuál destapas primero?','Si suena el timbre, ¿cuál quieres?','¿Cuál le hace falta a tu tocador?','¿Cuál metes primero en la bolsa?','Escoge el que te llega a la casa'],
 tonos=['Pruébate el tono antes de pedirlo','Encuentra tu tono sin salir de la casa','¿Cuál color eres hoy?','Tu próximo labial se prueba en pantalla','Tócalo en la pantalla, míralo puesto'],
 facil=['Comprar maquillaje en 5 toques','Así pides en Arrebol, paso a paso','De la pantalla a tu puerta','¿Nunca has pedido por internet? Mira','Tan fácil que lo haces mientras esperas el bus'],
 lista=['5 razones para pedir desde la casa','Compra tranquila: así funciona','Lo que pasa cuando pides en Arrebol','Pedir sin susto se ve así'])
LISTAS=[('Pedir en Arrebol es así',['Escoges con calma','Te mandamos la foto real','Sabes el envío antes de pagar','Pagas por Nequi','Lo recibes en tu casa']),('Compra tranquila',['Te confirmamos existencias','Ves la foto real','Te ayudamos con el tono','Sabes el valor del envío','Si llega dañado, respondemos']),('Tu pedido, paso a paso',['Llenas tu bolsa','Pones tu dirección','Envías el mensaje','Te confirmamos todo','Suena el timbre']),('Te ahorras todo esto',['Salir de la casa','Hacer filas','Cargar bolsas','Adivinar tu tono','Pagar sin confirmar'])]
PUERTA=['Ding, dong. Es para ti','Suena el timbre. Ya sabes qué es','Tu antojo tocó la puerta','Abre: llegó lo tuyo','Y un día suena el timbre','Lo pediste tú. Llegó a tu casa','Corre, que tocaron']
ABRE=['El mejor momento: destaparlo','Y por fin es tuyo','Respira. Ábrelo despacio','Esa emoción de abrir la caja','Hoy la sorpresa es para ti']
CIERRE=['Pídelo hoy desde tu celular','Tu maquillaje, en tu puerta','Arma tu bolsa y pide por WhatsApp','¿A qué ciudad te lo enviamos?','¿Qué quieres que te llegue?','Entra, escoge y pide','¿Lo sumas a tu bolsa?']
FACIL=['Entras, escoges tu tono y envías el pedido por WhatsApp. El mensaje ya sale escrito 📲','Llenas tu bolsa, pones tu dirección y tocas enviar. Todo desde el celular 📲','Sin filas y sin salir de la casa: escoges, pones tu dirección y pides por WhatsApp 📲','Pruébate el tono en pantalla, arma tu bolsa y pide por WhatsApp 📲']
CONFIA=['Te mandamos la foto real y el valor del envío antes de que pagues.','Primero te confirmamos existencias y envío. Después pagas por Nequi.','¿Dudas con el tono? Te ayudamos a elegir por el chat.','Somos de Medellín y enviamos a tu ciudad. El envío te lo decimos antes de pagar.','Si algo llega dañado, nos escribes y te respondemos.']
PREG=['¿Qué te gustaría que te llegara? 👇','¿A qué ciudad te lo enviamos? 👇','Etiqueta a quien le harías sonar el timbre 👇','¿Qué sería lo primero en tu bolsa? 👇','¿Para ti o para regalar? 👇']
def historia(nombre,g,i,usados=None):
    """i = puesto en la fila: con eso rotan música, mesa, planos y frases para que dos videos seguidos nunca se parezcan"""
    usados=usados if usados is not None else set();R=random.Random(nombre);E=g['escenas'] if 'escenas' in g else [];ids=[]
    for s in E:
        for x in ([s['id']] if 'id' in s else s.get('ids',[])):
            if x not in ids:ids.append(x)
    ids=ids or list(g.get('ids',[]));ids=[x for x in ids if x in P];ps=[P[x] for x in ids];t=sum(p['p'] for p in ps);T=plata(t)
    tipo=re.sub(r'^\d+-','',nombre);real='-real-' in nombre;k=next((x for x in('adivina','cerca','kit','marca','voto','uno','elige','tip','lista','regalo','tonos') if tipo.replace('real-','').startswith(x)),'')
    ts=[s['t'] for s in E]
    if not k:k='elige' if 'elige' in ts else 'adivina' if 'adivina' in ts else 'tonos' if 'tonos' in ts else 'lista' if 'lista' in ts else 'tip' if 'tip' in ts else 'kit' if len(ps)>1 else 'uno'
    def di(c,**f):
        o=[x for x in G[c] if x not in usados] or G[c];x=o[(i*5+len(nombre))%len(o)];usados.add(x);return x.format(**f)
    m=MUS[i%7];q={'bpm':BPM[m][i%3],'semilla':(g.get('semilla') or 7)*7+i%7+1,'musica':m,'mesa':MESAS[(i*2+1)%7],'mesa2':MESAS[(i*2+4)%7]}
    pue=lambda b=5:{'t':'puerta','txt':PUERTA[i%len(PUERTA)],'b':b,**({'para':'ELLA','ciudad':'SU CASA'} if k=='regalo' else {})};ab=lambda b=6:{'t':'abre','txt':ABRE[i%len(ABRE)],'b':b,**({'tarjeta':'Para ti, amiga'} if k=='regalo' else {})};ru={'t':'ruta','b':5,'ciudades':[['BOGOTÁ','CALI','PASTO','TU CIUDAD'],['BARRANQUILLA','PEREIRA','IBAGUÉ','TU CIUDAD'],['CARTAGENA','BUCARAMANGA','NEIVA','TU CIUDAD'],['MANIZALES','CÚCUTA','MONTERÍA','TU CIUDAD']][i%4]}
    ci={'t':'cierre','b':5,'txt':CIERRE[(i*3)%len(CIERRE)]};tie=lambda pasos,b=3,**z:{'t':'tienda','ids':ids[:4],'pasos':pasos,'b':b,**z}
    final=[[pue(6)],[ab(6)],[pue(5),ab(5)],[ru,ab(5)]][i%4];corto=[[pue(6)],[ab(6)],[ru]][i%3];ro=ROSTROS[(i*5)%len(ROSTROS)]
    h=lambda c,**f:di(c,**f)
    def abre_con(txt,foto=None):  # primer plano: rota entre rostro, revista, celular y puerta
        z=(i//2)%4;f=foto or ro
        return {'t':'emocion','foto':f,'txt':txt,'b':4} if z==0 else {'t':'gancho','modo':'revista','foto':f,'txt':txt,'b':4} if z==1 else {'t':'gancho','modo':'celular','foto':f,'txt':txt,'b':4} if z==2 else {'t':'puerta','txt':txt,'b':5}
    precios='; '.join(f"{p['b']} {nom(p)} {plata(p['p'])}" for p in ps);tag=['#maquillaje','#Medellin'];emo='💌';venta=''
    if real:
        rs=[dict(s) for s in E if s['t']=='real']
        if k=='adivina':
            x=rs[0];x['txt']=h('adivina');x['modo']='linterna' if i%4<2 else 'normal';esc=[x,tie(['ficha','enviar'],3)]+corto;tx=x['txt'];tag.append('#AdivinaElPrecio');emo='👀';venta=f"{nom(ps[0])}, de {ps[0]['b']}. Comenta tu número, sin trampa."
        elif k=='cerca':
            a=rs[0];a['txt']=h('cerca');b=rs[-1];b['tomas'][-1][3]=min(4,b['tomas'][-1][3]);esc=[a,b,tie(['ficha','enviar'],3)]+final;tx=a['txt'];p=ps[0];venta=f"{p['b']}, {p['n']}: {plata(p['p'])}, más envío.";emo='✨'
        elif k=='voto':
            a=rs[0];a['txt']=h('voto');ids=ids or ['rr-cherry','mo-glowrubor'];ids=[x for x in ids if x in P] or list(P)[:2]
            for b in rs[1:]:b['tomas'][0][3]=3
            n3=[b.get('nom','') for b in rs[1:]];esc=rs+[tie(['probador'] if i%2 else ['portada'],4,num=None),*corto];tx=a['txt'];venta='\n'.join(f'{j+1}. {x}' for j,x in enumerate(n3))+'\n\nComenta tu número.';ci['txt']='Comenta 1, 2 o 3';emo='💄'
        else:
            a=rs[0];b=next((p['b'] for p in ps),'');tx=a['txt']=h('marca',b=b,t=T) if k=='marca' else h('kit',t=T,n=len(ps))
            for s in rs[1:]:s['tomas']=[[*s['tomas'][-1][:3],3]];s['sale']=.10
            esc=rs+[{'t':'total'},tie(['bolsa','enviar'],3)]+corto;venta=f"{precios}. Todo por {T}, más envío.";emo='🛍️'
    elif k in('kit','marca','regalo'):
        b=ps[0]['b'];tx=h(k,b=b,t=T,n=len(ps)) if k!='kit' or i%3 else h('casa');n=len(ps);esc=[abre_con(tx)]+[{'t':'producto','id':x,'b':3 if n<4 else 2.5} for x in ids]+[{'t':'total'},tie(['datos','enviar'] if i%2 else ['bolsa','enviar'],2.5 if n>3 else 3)]+([ab(5)] if esc_puerta(i) else [pue(5)] if n>2 else [pue(5),ab(5)]);venta=f"{precios}. Todo por {T}, más envío.";emo='🎁' if k=='regalo' else '🛍️'
        if k=='regalo':ci['txt']='¿A quién se lo mandas?'
    elif k=='adivina':
        tx=h('adivina');f0=ps[0]['f'][0];esc=[abre_con(tx),{'t':'adivina','id':ids[0],'modo':'raspa'},tie(['ficha','enviar'],3),*corto[:1]];tag.append('#AdivinaElPrecio');emo='👀';venta=f"{ps[0]['b']}, {ps[0]['n']}. Comenta tu número, sin trampa."
    elif k=='elige':
        tx=h('elige');el=[s for s in E if s['t']=='elige'][:2];esc=[abre_con(tx)]+[{**s,'b':5} for s in el]+[tie(['ficha','enviar'] if i%2 else ['portada','enviar'],3),pue(5)];ci['txt']='Comenta tus letras y arma tu bolsa';venta='Escribe tus letras y etiqueta a quien siempre escoge lo contrario.';tag.append('#AoB');emo='💄'
    elif k=='uno':
        p=ps[0];tx=h('consentir');esc=[abre_con(tx),{'t':'producto','id':ids[0],'b':5,'solo':1},tie(['ficha','datos','enviar'],3)]+final;venta=f"{p['b']}, {p['n']}: {plata(p['p'])}, más envío.";emo='💋'
    elif k=='tonos':
        lab=[x for x,p in P.items() if p['c']=='labios' and len(p.get('t',[]))>2];ids=[lab[(i*7)%len(lab)]];to=next(s for s in E if s['t']=='tonos');tx=h('tonos');esc=[{'t':'tienda','ids':ids,'pasos':['probador'],'b':5,'num':None,'txts':{'probador':tx}},{**to,'b':2.5},tie(['ficha','enviar'],3,num=None)]+final;venta='Tonos para inspirarte: '+', '.join(x[0].lower() for x in to['tonos'])+'. Los colores en pantalla son de referencia.';tag.append('#labiales');emo='💄'
    elif k=='tip':
        d_=list(P);ids=[d_[(i*11+3)%len(d_)],d_[(i*17+8)%len(d_)]];tx=h('facil');esc=[abre_con(tx),tie(['portada','probador','ficha','datos','enviar'],3),{'t':'chat','ids':ids,'b':5}]+[pue(5)];venta='1. Entra a la tienda\n2. Pruébate el tono en pantalla\n3. Elige lo tuyo\n4. Dinos a dónde va\n5. Envía el pedido por WhatsApp';emo='📲'
    else:
        d_=list(P);ids=[d_[(i*13+5)%len(d_)],d_[(i*19+2)%len(d_)]];L=LISTAS[(i//3)%len(LISTAS)];tx=h('lista');esc=[abre_con(tx),{'t':'lista','titulo':L[0],'items':L[1],'b':3},tie(['bolsa','enviar'],3,num=None),*corto];venta=L[0]+':\n'+'\n'.join('✔️ '+x for x in L[1]);emo='📦'
    # el mismo tipo de escena no se repite pegado y el video no pasa de unos 20 segundos
    B=60/q['bpm'];lar=lambda s:(sum(s['b']) if isinstance(s.get('b'),list) else s['b']*len(s['pasos'])) if s['t']=='tienda' else sum(x[3] for x in s['tomas']) if s['t']=='real' else 12 if s['t']=='adivina' else (len(s['items'])+s['b']) if s['t']=='lista' else s['b']*len(s['tonos']) if s['t']=='tonos' else s.get('b',4)
    esc=[s for j,s in enumerate(esc) if not(s['t']=='puerta' and any(x['t']=='puerta' for x in esc[:j]))]
    if not any(s['t'] in('puerta','abre','ruta') for s in esc[1:]):esc.append(ab(5))
    while sum(map(lar,esc+[ci]))*B>20.5 and sum(s['t'] in('puerta','abre','ruta') for s in esc)>1:esc.pop(max(j for j,s in enumerate(esc) if s['t'] in('puerta','ruta','abre') and j>0) if sum(s['t'] in('puerta','abre','ruta') for s in esc[1:])>0 else 0)
    q['escenas']=esc+[ci]
    for s in q['escenas']:
        if s['t']=='tienda':s['ids']=s['ids'] or ids[:4]
    if len(tag)<4:tag.append(['#ComprasOnline','#Unboxing','#MaquillajeColombia'][i%3])
    tag.append('#Colombia');texto=f"{tx} {emo}\n\n{venta}\n\n{FACIL[i%4]} {CONFIA[(i*2+1)%5]}\n\n👉 {WEB}\n{ILU}\n\n"+(PREG[i%5]+'\n\n' if k not in('voto','elige','adivina') else '')+' '.join(tag[:4])
    return q,texto
def esc_puerta(i):return (i//2)%4==3
if __name__=='__main__':
    C=json.load(open(A+'/videos/calendario.json',encoding='utf8'));us=set();n=0;sol=set(sys.argv[2:])
    for i,x in enumerate(C):
        f=f"{A}/videos/{x['video']}.json"
        if x['cuando']<sys.argv[1] or not os.path.exists(f):continue
        g=json.load(open(f,encoding='utf8'))
        if g.get('campana'):continue
        q,t=historia(x['video'],g,i,us);q['campana']=1;json.dump(q,open(f,'w',encoding='utf8'),ensure_ascii=False,indent=1);x['texto']=t;n+=1
        if os.path.exists(f[:-5]+'.mp4'):os.remove(f[:-5]+'.mp4')
    json.dump(C,open(A+'/videos/calendario.json','w',encoding='utf8'),ensure_ascii=False,indent=1);print(n,'videos con historia nueva')
