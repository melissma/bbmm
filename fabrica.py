#!/usr/bin/env python3
"""Arma guiones y textos distintos para los reels de cada hora, y los agrega a videos/calendario.json.
Uso: python3 fabrica.py CUANTOS [--desde 2026-12-30T14:00] [--probar]
Lee catalogo.json (nunca usa agotados), revisa videos/*.json para no repetir la misma combinación y reparte
las fechas cada hora de 8:00 a 21:00 de Bogotá, después de lo último del calendario. Después: python3 render.py"""
import unicodedata,json,glob,random,re,sys,os,datetime as D
A=os.path.dirname(os.path.abspath(__file__));N=int(sys.argv[1]);probar='--probar' in sys.argv
C=json.load(open(A+'/catalogo.json',encoding='utf8'))['productos'];P=[p for p in C if not p.get('ag') and not p.get('off') and p['p']]
de={p['id']:p for p in P};plata=lambda n:'$'+f'{n:,}'.replace(',','.');nom=lambda p:p['n'].split(',')[0];tipo=lambda p:(p['n'].split(',')+[''])[1].strip() or nom(p)
usados=set();num=0;ganchos=[]
for f in sorted(glob.glob(A+'/videos/[0-9]*.json')):
    g=json.load(open(f,encoding='utf8'));num=max(num,int(os.path.basename(f)[:3]))
    e=g.get('escenas',[]);ids=sorted(x for s in e for x in ([s['id']] if 'id' in s else s.get('ids',[])));usados.add((e[1]['t'] if len(e)>1 else '')+':'+','.join(ids) if ids else 'x:'+json.dumps(e[1:-1],ensure_ascii=False,sort_keys=True))
    if e and e[0].get('txt'):ganchos.append(e[0]['txt'])
ult0=[json.load(open(f,encoding='utf8')) for f in sorted(glob.glob(A+'/videos/[0-9]*-marca-*.json'))[-3:]]
R=random.Random(num*7919+N);F=['f-artista','f-boca','f-borla','f-cara','f-carro','f-liner','f-ojo','f-polvos','f-rizos','f-rosado','i-swatch-labio','i-compacto','i-lapiz-labio','i-polvo','i-labio-brillo']
F_CAT={'labios':['f-boca','f-rosado','f-carro','i-swatch-labio','i-lapiz-labio','i-labio-brillo'],'ojos':['f-ojo','f-liner','f-artista'],'rostro':['f-cara','f-polvos','f-borla','i-compacto','i-polvo'],'mejillas':['f-cara','f-rizos','f-rosado'],'brochas':['f-borla','f-polvos']}
QUE={'labios':'labios','ojos':'ojos','rostro':'rostro','mejillas':'mejillas'}
WEB='arrebol-maquillaje.netlify.app';ILU='Fotos ilustrativas.'
ult=[de[e['id']]['b'] for g in ult0 for e in g['escenas'][1:2] if e.get('id') in de];foto_ult=['']
def foto(c=None):
    o=[f for f in (F_CAT.get(c) or F) if f not in foto_ult[-4:]] or [f for f in F if f not in foto_ult[-4:]];f=R.choice(o);foto_ult.append(f);return f
def di(op,**k):
    o=[x for x in op if x.format(**k) not in ganchos[-60:]] or op;t=R.choice(o).format(**k);ganchos.append(t);return t
def techo(n):
    for m in(5000,10000):
        t=(n//m+1)*m
        if t-n<=4500:return t
    return (n//5000+1)*5000
TAG=lambda *x:' '.join(['#maquillaje','#Medellin']+list(x))
def guion(*e):return {'bpm':R.choice([112,116,118,120,122,124,126]),'semilla':R.randrange(1,9999),'escenas':list(e)}
def t_adivina():
    p=R.choice([p for p in P]);g=di(['Adivina el precio antes del cero','¿Cuánto crees que vale?','Di un precio antes de que se acabe el tiempo','¿Le atinas al precio?','Tienes 3 segundos: ¿cuánto vale?'])
    return 'adivina-'+p['id'],guion({'t':'gancho','foto':foto(p['c']),'txt':g},{'t':'adivina','id':p['id']},{'t':'cierre','txt':R.choice(['¿Le atinaste? Comenta qué precio pensaste','¿Más caro o más barato de lo que creías?','Comenta el número que dijiste'])}),f"{g} 👀\n\n{nom(p)}, de {p['b']}. Comenta sin trampa. Pide por WhatsApp desde {WEB}. {ILU}\n\n{TAG('#AdivinaElPrecio','#Colombia')}"
def t_elige():
    c=R.choice(['labios','labios','rostro','ojos','mejillas']);l=[p for p in P if p['c']==c];R.shuffle(l);l.sort(key=lambda p:p['p']);k=R.randrange(0,max(1,len(l)-5));s=l[k:k+6];R.shuffle(s);pares=[s[i:i+2] for i in range(0,len(s)-1,2)][:3]
    if len(pares)<2 or not distintos([p for x in pares for p in x]):return None
    g=di(['¿A o B? Edición '+QUE[c],'Solo puedes quedarte con uno de cada par','Escoge rápido: ¿A o B?','¿Cuál te llevas? '+QUE[c].capitalize(),'Tu amiga escoge A. ¿Y tú?'])
    return 'elige-'+c,guion({'t':'gancho','foto':foto(c),'txt':g},*[{'t':'elige','ids':[a['id'],b['id']]} for a,b in pares],{'t':'cierre','txt':f"Comenta tus {'tres' if len(pares)==3 else 'dos'} letras"}),f"{g} 💄\n\nEscribe tus letras y etiqueta a quien siempre escoge lo contrario. Pide por WhatsApp desde {WEB}. {ILU}\n\n{TAG('#AoB','#Colombia')}"
def kit(ps,g,nombre,texto,cierre):
    t=sum(p['p'] for p in ps);return nombre,guion({'t':'gancho','foto':foto(),'txt':g},*[{'t':'producto','id':p['id'],'b':3} for p in ps],{'t':'total'},{'t':'cierre','txt':cierre}),texto.format(t=plata(t),l=', '.join(tipo(p).lower() for p in ps))
def distintos(ps):return len({p['f'][0] for p in ps})==len(ps)
def t_kit():
    n=R.choice([3,3,4]);cs=R.sample(['labios','rostro','ojos','mejillas'],n) if n<=4 else [];ps=[R.choice([p for p in P if p['c']==c]) for c in cs]
    if not distintos(ps):return None
    t=sum(p['p'] for p in ps);x=plata(techo(t));g=di(['{n} productos por menos de {x}','Con {x} te alcanza para esto','Kit de {n} por menos de {x}','¿Qué compras con {x}? Mira','Tu cosmetiquera por menos de {x}'],n=n,x=x)
    return kit(ps,g,'kit-'+'-'.join(p['id'] for p in ps)[:40],f"{g} ✨\n\n{{l}}. Todo por {{t}}, más envío. Pide por WhatsApp desde {WEB}. {ILU}\n\n¿Qué le cambiarías? 👇\n\n{TAG('#MaquillajeEconomico','#Colombia')}",R.choice(['Arma tu bolsa y pide por WhatsApp','¿Qué le cambiarías al kit?','Guárdalo para tu próxima compra']))
def t_marca():
    b=R.choice([b for b in sorted({p['b'] for p in P}) if b not in ult[-3:]]);l=[p for p in P if p['b']==b]
    if len(l)<3:return None
    ps=R.sample(l,3)
    if not distintos(ps):return None
    ult.append(b);t=sum(p['p'] for p in ps);g=di(['3 de {b} para empezar','Para arrancar con {b}','Combo {b} por {t}','{b}: tres que se llevan bien'],b=b,t=plata(t))
    return kit(ps,g,'marca-'+re.sub(r'\W','',b.lower()),f"{g} 💕\n\n{{l}}. Los 3 por {{t}}, más envío. Pide por WhatsApp desde {WEB}. {ILU}\n\n¿Cuál ya probaste? 👇\n\n{TAG('#'+re.sub(r'\\W','',b.replace(' ','')),'#Colombia')}",'¿Cuál ya probaste de la marca?')
def t_uno():
    p=R.choice(P);c=p['c'];x=plata(techo(p['p']));g=di(['Un antojo de menos de {x}','Si hoy compras solo uno, mira este','{q} por {v}','El detalle que le falta a tu cosmetiquera','Para retocarte sin gastar mucho'],x=x,q=tipo(p).capitalize(),v=plata(p['p']))
    return 'uno-'+p['id'],guion({'t':'gancho','foto':foto(c),'txt':g},{'t':'producto','id':p['id'],'solo':1,'b':6},{'t':'cierre','txt':R.choice(['¿Para ti o para regalar?','Pídelo por WhatsApp desde la página','¿Lo sumas a tu bolsa?'])}),f"{g} 💋\n\n{p['b']}, {p['n']}: {plata(p['p'])}, más envío. Pide por WhatsApp desde {WEB}. {ILU}\n\n{TAG('#'+(QUE.get(c) or 'accesorios'),'#Colombia')}"
def t_regalo():
    l=[p for p in P if p['p']<=36000 and not re.search('base|corrector|polvo|cushion',p['n'].lower())];ps=R.sample(l,2)
    if not distintos(ps) or ps[0]['c']==ps[1]['c']:return None
    t=sum(p['p'] for p in ps);g=di(['Regalo listo por {t}','¿Amiga secreta? Dos cosas por menos de {x}','Detalle para tu mamá por {t}','Para la amiga que ama maquillarse'],t=plata(t),x=plata(techo(t)))
    return kit(ps,g,'regalo-'+ps[0]['id']+'-'+ps[1]['id'],f"{g} 🎁\n\n{{l}}. Los 2 por {{t}}, más envío. Pide por WhatsApp desde {WEB}. {ILU}\n\nEtiqueta a quien se lo darías 👇\n\n{TAG('#Regalos','#Colombia')}",'¿A quién se lo regalas?')
TONOS=[('¿Cuál rojo es el tuyo?',[('Cereza','#A3122B'),('Fresa','#C9202E'),('Ladrillo','#9C3A2A'),('Granate','#6E1420')]),('Rosados de menos a más',[('Pétalo','#E3A0A8'),('Chicle','#D9698A'),('Rosa vieja','#B4636B'),('Frambuesa','#A92A55')]),('Terracotas para todos los días',[('Arcilla','#B8654A'),('Canela','#A65E45'),('Teja','#A8452F'),('Cobre','#96502F')]),('Ciruelas y vinos',[('Uva','#5E2742'),('Ciruela','#7A2E4C'),('Vino','#6A1A2C'),('Mora','#4D1D33')]),('Corales para el sol',[('Melón','#E88A6A'),('Coral','#E0604F'),('Papaya','#E2734A'),('Sandía','#D8485A')]),('Del más claro al más oscuro',[('Vainilla','#D9A08A'),('Caramelo','#B87455'),('Avellana','#8F5140'),('Chocolate','#5C2E22')]),('¿Mate o con brillo? Primero el color',[('Nude','#C08573'),('Rosa seco','#B0686A'),('Rojo clásico','#B3121F'),('Marrón','#7B4030')])]
def t_tonos():
    g,l=R.choice(TONOS);ganchos.append(g);return 'tonos-'+re.sub(r'\W+','-',l[0][0].lower()),guion({'t':'gancho','foto':foto('labios'),'txt':g},{'t':'tonos','tonos':[list(x) for x in l]},{'t':'cierre','txt':'Comenta tu tono y pruébate más en la página'}),f"{g} 💄\n\nComenta el tuyo: {', '.join(x[0].lower() for x in l)}. En {WEB} te pruebas colores en pantalla. Los tonos son de referencia.\n\n{TAG('#labiales','#Colombia')}"
TIPS=[('3 trucos para que la pestañina no se empaste',[('Limpia la varilla','Pásala por el borde antes de aplicar.','i-mascara'),('Capas delgadas','Dos finas se ven mejor que una gruesa.','f-ojo'),('Espera un momento','Deja secar antes de la segunda capa.','i-mascara-uso')]),('Cómo aplicar rubor líquido sin manchas',[('Poca cantidad','Empieza con un punto y suma si hace falta.','i-rubor-coral'),('A toques','Difumina con el dedo o una esponja, sin arrastrar.','i-esponja'),('Antes del polvo','Lo líquido se mezcla mejor sobre la base sin sellar.','f-cara')]),('3 pasos para unas cejas parejas',[('Péinalas','Hacia arriba, para ver dónde falta pelo.','i-ceja'),('Rellena poco','Trazos cortos solo en los espacios.','f-ojo'),('Fija','Un gel las deja en su lugar.','f-artista')]),('Base sin que se note',[('Prepara la piel','Hidratante y unos minutos de espera.','f-cara'),('Del centro hacia afuera','Pon menos producto en los bordes.','i-base'),('Revisa el cuello','Que no se marque la línea.','f-rosado')]),('Delineado fácil para principiantes',[('Marca puntos','Tres puntos sobre las pestañas.','i-delineador'),('Únelos','Trazos cortos, sin afán.','f-liner'),('Corrige','Un copito con corrector limpia el borde.','f-ojo')]),('Labios definidos en 3 pasos',[('Hidrata','Bálsamo unos minutos antes.','i-balsamo'),('Delinea','Sigue el borde natural.','i-lapiz-labio'),('Rellena','Color o brillo en el centro.','i-gloss')]),('Cuida tus esponjas y borlas',[('Lávalas seguido','Con jabón suave y agua tibia.','i-esponja'),('Déjalas secar','Al aire, nunca guardadas húmedas.','i-borla'),('Cámbialas','Si se rompen o huelen raro, ya fue.','f-borla')]),('Corrector que no se cuartea',[('Hidrata la ojera','Una capa fina de crema antes.','f-cara'),('Menos es más','Tres puntos bastan.','i-corrector'),('Sella con poco polvo','Solo donde se marca la línea.','i-polvo')])]
def t_tip():
    g,l=R.choice(TIPS);ganchos.append(g);return 'tip-'+re.sub(r'\W+','-',g.lower())[:28].strip('-'),guion({'t':'gancho','foto':foto(),'txt':g},*[{'t':'tip','foto':f,'n':str(i+1),'txt':a,'sub':b,'b':4} for i,(a,b,f) in enumerate(l)],{'t':'cierre','txt':'Guárdalo para la próxima vez'}),f"{g} ✨\n\nGuárdalo y mándaselo a quien está aprendiendo. ¿Cuál te sirvió más? 👇\n\nTienda de Medellín: {WEB}\n\n{TAG('#makeuptips','#Colombia')}"
LISTAS=[('Lo que no falta en mi bolso',['Bálsamo o brillo','Polvo compacto','Papeletas antigrasa','Lápiz de labios','Espejo pequeño']),('Maquillaje para ir a la oficina',['Hidratante y base ligera','Corrector donde haga falta','Rubor suave','Pestañina','Labio nude']),('Kit de emergencia para una fiesta',['Fijador','Pestañina','Rubor','Brillo de labios','Copitos']),('Antes de comprar una base, revisa',['Tu subtono','Mate o luminosa','Luz natural','El tono del cuello','La fecha de vencimiento']),('Mi orden para desmaquillarme',['Ojos primero','Labios','Rostro','Jabón suave','Hidratante']),('Primera cosmetiquera: compra en este orden',['Bálsamo','Corrector','Pestañina','Rubor','Brillo o labial'])]
def t_lista():
    g,l=R.choice(LISTAS);ganchos.append(g);return 'lista-'+re.sub(r'\W+','-',g.lower())[:28].strip('-'),guion({'t':'gancho','foto':foto(),'txt':g},{'t':'lista','titulo':g,'items':l},{'t':'cierre','txt':'Guárdalo. ¿Qué le agregas?'}),f"{g} 📝\n\nGuárdalo. ¿Qué le falta a la lista? 👇\n\nTienda de Medellín: {WEB}\n\n{TAG('#makeuptips','#Colombia')}"
# De cada 14: 3 kits, 2 marcas, 2 para adivinar, 2 A o B, 2 de un producto, 1 regalo, y tonos, consejos o listas en el resto
TURNO=[t_elige,t_kit,t_tip,t_adivina,t_uno,t_marca,t_tonos,t_kit,t_adivina,t_elige,t_lista,t_marca,t_uno,t_regalo]
cal=json.load(open(A+'/videos/calendario.json',encoding='utf8'));Z=D.timezone(D.timedelta(hours=-5))
if '--desde' in sys.argv:t=D.datetime.fromisoformat(sys.argv[sys.argv.index('--desde')+1]).replace(tzinfo=Z)-D.timedelta(hours=1)
else:t=max([D.datetime.fromisoformat(c['cuando']) for c in cal]+[D.datetime.now(Z)])
ocup={c['cuando'][:13] for c in cal};nuevos=[];i=len(cal);fallos=0
while len(nuevos)<N and fallos<4000:
    f=TURNO[i%len(TURNO)];r=f()
    if r:
        e=r[1]['escenas'];ids=sorted(x for s in e for x in ([s['id']] if 'id' in s else s.get('ids',[])));k=(e[1]['t']+':'+','.join(ids)) if ids else 'x:'+json.dumps(e[1:-1],ensure_ascii=False,sort_keys=True)
    if not r or k in usados:
        fallos+=1
        if fallos%60==0:i+=1
        continue
    usados.add(k);i+=1;num+=1
    while True:
        t=(t+D.timedelta(hours=1)).replace(minute=0,second=0,microsecond=0)
        if 8<=t.hour<=21 and t.isoformat()[:13] not in ocup:break
    n=f'{num:03}-'+unicodedata.normalize('NFD',r[0]).encode('ascii','ignore').decode().strip('-');nuevos.append({'cuando':t.isoformat(),'video':n,'texto':r[2],'programado':False})
    if not probar:json.dump(r[1],open(f'{A}/videos/{n}.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
if not probar:
    cal=sorted(cal+nuevos,key=lambda c:c['cuando']);json.dump(cal,open(A+'/videos/calendario.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
for c in nuevos:print(c['cuando'][:16],c['video'],'|',c['texto'].split('\n')[0])
