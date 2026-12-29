#!/usr/bin/env python3
"""Arma guiones y textos distintos para los reels de cada hora, y los agrega a videos/calendario.json.
Uso: python3 fabrica.py CUANTOS [--desde 2026-12-30T14:00] [--probar] [--3d | --foto]
Horas impares: videos en 3D (tres.py). Horas pares: con fotos. --3d o --foto llena solo unas u otras.
Lee catalogo.json (nunca usa agotados), revisa videos/*.json para no repetir la misma combinación y reparte
las fechas cada hora de 8:00 a 21:00 de Bogotá, después de lo último del calendario. Después: python3 render.py"""
import unicodedata,json,glob,random,re,sys,os,datetime as D
A=os.path.dirname(os.path.abspath(__file__));N=int(sys.argv[1]);probar='--probar' in sys.argv
C=json.load(open(A+'/catalogo.json',encoding='utf8'))['productos'];P=[p for p in C if not p.get('ag') and not p.get('off') and p['p']]
de={p['id']:p for p in P};plata=lambda n:'$'+f'{n:,}'.replace(',','.');nom=lambda p:p['n'].split(',')[0];tipo=lambda p:(p['n'].split(',')+[''])[1].strip() or nom(p)
usados=set();num=0;ganchos=[]
for f in sorted(glob.glob(A+'/videos/[0-9]*.json')):
    g=json.load(open(f,encoding='utf8'));num=max(num,int(os.path.basename(f)[:3]))
    e=g.get('escenas',[]);ids=sorted(x for s in e for x in ([s['id']] if 'id' in s else s.get('ids',[])));usados.add(((e[1]['t']+(e[0].get('esc') or '')) if len(e)>1 else '')+':'+','.join(ids) if ids else 'x:'+json.dumps(e[1:-1],ensure_ascii=False,sort_keys=True))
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
NUEVOS={p['id'] for p in P[-16:]};esc=lambda l:R.choices(l,[4 if p['id'] in NUEVOS else 1 for p in l])[0]  # lo recién agregado sale más
ult_el=[os.path.basename(f)[10:-5] for f in sorted(glob.glob(A+'/videos/[0-9]*-elige-*.json'))][-2:]
def techo(n):
    for m in(5000,10000):
        t=(n//m+1)*m
        if t-n<=4500:return t
    return (n//5000+1)*5000
TAG=lambda *x:' '.join(['#maquillaje','#Medellin']+list(x))
def guion(*e):return {'bpm':R.choice([112,116,118,120,122,124,126]),'semilla':R.randrange(1,9999),'escenas':list(e)}
def t_adivina():
    p=esc(P);g=di(['Adivina el precio antes del cero','¿Cuánto crees que vale?','Di un precio antes de que se acabe el tiempo','¿Le atinas al precio?','Tienes 3 segundos: ¿cuánto vale?','¿Cuánto pagarías por este?','Pon tu precio antes del cero'])
    return 'adivina-'+p['id'],guion({'t':'gancho','foto':foto(p['c']),'txt':g},{'t':'adivina','id':p['id']},{'t':'cierre','txt':R.choice(['¿Le atinaste? Comenta qué precio pensaste','¿Más caro o más barato de lo que creías?','Comenta el número que dijiste'])}),f"{g} 👀\n\n{p['b']}, {p['n']}. Comenta sin trampa. Pide por WhatsApp desde {WEB}. {ILU}\n\n{TAG('#AdivinaElPrecio','#Colombia')}"
def t_elige():
    c=R.choice([x for x in ['labios','rostro','ojos','mejillas'] if x not in ult_el[-2:]]);l=[p for p in P if p['c']==c];R.shuffle(l);l.sort(key=lambda p:p['p']);k=R.randrange(0,max(1,len(l)-5));s=l[k:k+6];R.shuffle(s);pares=[s[i:i+2] for i in range(0,len(s)-1,2)][:3]
    if len(pares)<2 or not distintos([p for x in pares for p in x]):return None
    ult_el.append(c);g=di(['¿A o B? Edición '+QUE[c],'Solo puedes quedarte con uno de cada par','Escoge rápido: ¿A o B?','¿Cuál te llevas? '+QUE[c].capitalize(),'Tu amiga escoge A. ¿Y tú?','¿Cuál se queda en tu bolso?','Tres rondas, una sola respuesta'])
    return 'elige-'+c,guion({'t':'gancho','foto':foto(c),'txt':g},*[{'t':'elige','ids':[a['id'],b['id']]} for a,b in pares],{'t':'cierre','txt':f"Comenta tus {'tres' if len(pares)==3 else 'dos'} letras"}),f"{g} 💄\n\nEscribe tus letras y etiqueta a quien siempre escoge lo contrario. Pide por WhatsApp desde {WEB}. {ILU}\n\n{TAG('#AoB','#Colombia')}"
def kit(ps,g,nombre,texto,cierre):
    t=sum(p['p'] for p in ps);return nombre,guion({'t':'gancho','foto':foto(),'txt':g},*[{'t':'producto','id':p['id'],'b':3} for p in ps],{'t':'total'},{'t':'cierre','txt':cierre}),texto.format(t=plata(t),l=(lambda x:x[0].upper()+x[1:])(', '.join(tipo(p).lower() for p in ps)))
def distintos(ps):return len({p['f'][0] for p in ps})==len(ps)
def t_kit():
    n=R.choice([3,3,4]);cs=R.sample(['labios','rostro','ojos','mejillas'],n) if n<=4 else [];ps=[esc([p for p in P if p['c']==c]) for c in cs]
    if not distintos(ps):return None
    t=sum(p['p'] for p in ps);x=plata(techo(t));g=di(['{n} productos por menos de {x}','Con {x} te alcanza para esto','Kit de {n} por menos de {x}','¿Qué compras con {x}? Mira','Tu cosmetiquera por menos de {x}','{n} cosas, menos de {x}','Empieza el año con {n} por menos de {x}'],n=n,x=x)
    return kit(ps,g,'kit-'+'-'.join(p['id'] for p in ps)[:40],f"{g} ✨\n\n{{l}}. Todo por {{t}}, más envío. Pide por WhatsApp desde {WEB}. {ILU}\n\n¿Qué le cambiarías? 👇\n\n{TAG('#MaquillajeEconomico','#Colombia')}",R.choice(['Arma tu bolsa y pide por WhatsApp','¿Qué le cambiarías al kit?','Guárdalo para tu próxima compra']))
def t_marca():
    b=R.choice([b for b in sorted({p['b'] for p in P}) if b not in ult[-3:]]);l=[p for p in P if p['b']==b]
    if len(l)<3:return None
    ps=R.sample(l,3)
    if not distintos(ps):return None
    ult.append(b);t=sum(p['p'] for p in ps);g=di(['3 de {b} para empezar','Para arrancar con {b}','Combo {b} por {t}','{b}: tres que se llevan bien','¿Conoces {b}? Empieza por aquí','{b} en 3 productos'],b=b,t=plata(t))
    return kit(ps,g,'marca-'+re.sub(r'\W','',b.lower()),f"{g} 💕\n\n{{l}}. Los 3 por {{t}}, más envío. Pide por WhatsApp desde {WEB}. {ILU}\n\n¿Cuál ya probaste? 👇\n\n{TAG('#'+re.sub('[^A-Za-z0-9]','',b),'#Colombia')}",'¿Cuál ya probaste de la marca?')
def t_uno():
    p=esc(P);c=p['c'];x=plata(techo(p['p']));g=di(['Un antojo de menos de {x}','Si hoy compras solo uno, mira este','{q} por {v}','El detalle que le falta a tu cosmetiquera','Para retocarte sin gastar mucho','¿Ya tienes {m}? Mira este','Tu próximo consentido por {v}'],x=x,q=tipo(p).capitalize(),m=tipo(p)[0].lower()+tipo(p)[1:],v=plata(p['p']))
    return 'uno-'+p['id'],guion({'t':'gancho','foto':foto(c),'txt':g},{'t':'producto','id':p['id'],'solo':1,'b':6},{'t':'cierre','txt':R.choice(['¿Para ti o para regalar?','Pídelo por WhatsApp desde la página','¿Lo sumas a tu bolsa?'])}),f"{g} 💋\n\n{p['b']}, {p['n']}: {plata(p['p'])}, más envío. Pide por WhatsApp desde {WEB}. {ILU}\n\n{TAG('#'+(QUE.get(c) or 'accesorios'),'#Colombia')}"
def t_regalo():
    l=[p for p in P if p['p']<=36000 and not re.search('base|corrector|polvo|cushion|bb cream',p['n'].lower())];ps=R.sample(l,2)
    if not distintos(ps) or ps[0]['c']==ps[1]['c']:return None
    t=sum(p['p'] for p in ps);g=di(['Regalo listo por {t}','¿Amiga secreta? Dos cosas por menos de {x}','Detalle para tu mamá por {t}','Para la amiga que ama maquillarse','Un detalle bonito por {t}','Dos cositas para regalar por {t}'],t=plata(t),x=plata(techo(t)))
    return kit(ps,g,'regalo-'+ps[0]['id']+'-'+ps[1]['id'],f"{g} 🎁\n\n{{l}}. Los 2 por {{t}}, más envío. Pide por WhatsApp desde {WEB}. {ILU}\n\nEtiqueta a quien se lo darías 👇\n\n{TAG('#Regalos','#Colombia')}",'¿A quién se lo regalas?')
TONOS=[('¿Cuál rojo es el tuyo?',[('Cereza','#A3122B'),('Fresa','#C9202E'),('Ladrillo','#9C3A2A'),('Granate','#6E1420')]),('Rosados de menos a más',[('Pétalo','#E3A0A8'),('Chicle','#D9698A'),('Rosa vieja','#B4636B'),('Frambuesa','#A92A55')]),('Terracotas para todos los días',[('Arcilla','#B8654A'),('Canela','#A65E45'),('Teja','#A8452F'),('Cobre','#96502F')]),('Ciruelas y vinos',[('Uva','#5E2742'),('Ciruela','#7A2E4C'),('Vino','#6A1A2C'),('Mora','#4D1D33')]),('Corales para el sol',[('Melón','#E88A6A'),('Coral','#E0604F'),('Papaya','#E2734A'),('Sandía','#D8485A')]),('Del más claro al más oscuro',[('Vainilla','#D9A08A'),('Caramelo','#B87455'),('Avellana','#8F5140'),('Chocolate','#5C2E22')]),('¿Mate o con brillo? Primero el color',[('Nude','#C08573'),('Rosa seco','#B0686A'),('Rojo clásico','#B3121F'),('Marrón','#7B4030')]),('Mauves para salir del nude',[('Lila','#B98A9E'),('Malva','#9E6278'),('Orquídea','#A8507F'),('Berenjena','#5A2A45')]),('Rojos fríos o cálidos: escoge',[('Tomate','#C93A26'),('Escarlata','#C41E2A'),('Rubí','#9B1238'),('Borgoña','#66142A')]),('Duraznos y cafés suaves',[('Durazno','#DE9A7E'),('Almendra','#C08468'),('Toffee','#A0623F'),('Moca','#74452F')])]
def t_tonos():
    g,l=R.choice(TONOS);ganchos.append(g);return 'tonos-'+re.sub(r'\W+','-',l[0][0].lower()),guion({'t':'gancho','foto':foto('labios'),'txt':g},{'t':'tonos','tonos':[list(x) for x in l]},{'t':'cierre','txt':'Comenta tu tono y pruébate más en la página'}),f"{g} 💄\n\nComenta el tuyo: {', '.join(x[0].lower() for x in l)}. En {WEB} te pruebas colores en pantalla. Los tonos son de referencia.\n\n{TAG('#labiales','#Colombia')}"
TIPS=[('3 trucos para que la pestañina no se empaste',[('Limpia la varilla','Pásala por el borde antes de aplicar.','i-mascara'),('Capas delgadas','Dos finas se ven mejor que una gruesa.','f-ojo'),('Espera un momento','Deja secar antes de la segunda capa.','i-mascara-uso')]),('Cómo aplicar rubor líquido sin manchas',[('Poca cantidad','Empieza con un punto y suma si hace falta.','i-rubor-coral'),('A toques','Difumina con el dedo o una esponja, sin arrastrar.','i-esponja'),('Antes del polvo','Lo líquido se mezcla mejor sobre la base sin sellar.','f-cara')]),('3 pasos para unas cejas parejas',[('Péinalas','Hacia arriba, para ver dónde falta pelo.','i-ceja'),('Rellena poco','Trazos cortos solo en los espacios.','f-ojo'),('Fija','Un gel las deja en su lugar.','f-artista')]),('Base sin que se note',[('Prepara la piel','Hidratante y unos minutos de espera.','f-cara'),('Del centro hacia afuera','Pon menos producto en los bordes.','i-base'),('Revisa el cuello','Que no se marque la línea.','f-rosado')]),('Delineado fácil para principiantes',[('Marca puntos','Tres puntos sobre las pestañas.','i-delineador'),('Únelos','Trazos cortos, sin afán.','f-liner'),('Corrige','Un copito con corrector limpia el borde.','f-ojo')]),('Labios definidos en 3 pasos',[('Hidrata','Bálsamo unos minutos antes.','i-balsamo'),('Delinea','Sigue el borde natural.','i-lapiz-labio'),('Rellena','Color o brillo en el centro.','i-gloss')]),('Cuida tus esponjas y borlas',[('Lávalas seguido','Con jabón suave y agua tibia.','i-esponja'),('Déjalas secar','Al aire, nunca guardadas húmedas.','i-borla'),('Cámbialas','Si se rompen o huelen raro, ya fue.','f-borla')]),('Corrector que no se cuartea',[('Hidrata la ojera','Una capa fina de crema antes.','f-cara'),('Menos es más','Tres puntos bastan.','i-corrector'),('Sella con poco polvo','Solo donde se marca la línea.','i-polvo')]),('Contorno en barra sin rayas',[('Marca suave','Una línea corta bajo el pómulo.','i-bronce'),('Difumina hacia arriba','Con esponja o brocha, a toques.','i-esponja'),('Mírate de lejos','Si se ve la raya, falta difuminar.','f-espejo')]),('Labial que no mancha los dientes',[('Quita el exceso','Presiona los labios con una servilleta.','f-boca'),('Limpia el borde de adentro','Pasa un dedo limpio por dentro del labio.','f-liner'),('Revisa la sonrisa','Mírate al espejo antes de salir.','f-espejo')]),('Polvo suelto sin exceso',[('Sacude la borla','Quita lo que sobra antes de aplicar.','f-borla'),('Presiona, no arrastres','Así no mueves la base.','i-polvo'),('Solo donde brilla','Frente, nariz y mentón.','f-cara')])]
def t_tip():
    g,l=R.choice(TIPS);ganchos.append(g);k=g.lower();cat='ojos' if re.search('pestañ|ceja|delinead',k) else 'labios' if re.search('labi',k) else 'mejillas' if 'rubor' in k else 'brochas' if re.search('esponja|borla',k) else 'rostro';return 'tip-'+re.sub(r'\W+','-',g.lower())[:28].strip('-'),guion({'t':'gancho','foto':foto(cat),'txt':g},*[{'t':'tip','foto':f,'n':str(i+1),'txt':a,'sub':b,'b':4} for i,(a,b,f) in enumerate(l)],{'t':'cierre','txt':'Guárdalo para la próxima vez'}),f"{g} ✨\n\nGuárdalo y mándaselo a quien está aprendiendo. ¿Cuál te sirvió más? 👇\n\nTienda de Medellín: {WEB}\n\n{TAG('#makeuptips','#Colombia')}"
LISTAS=[('Lo que no falta en mi bolso',['Bálsamo o brillo','Polvo compacto','Papeletas antigrasa','Lápiz de labios','Espejo pequeño']),('Maquillaje para ir a la oficina',['Hidratante y base ligera','Corrector donde haga falta','Rubor suave','Pestañina','Labio nude']),('Kit de emergencia para una fiesta',['Fijador','Pestañina','Rubor','Brillo de labios','Copitos']),('Antes de comprar una base, revisa',['Tu subtono','Mate o luminosa','Luz natural','El tono del cuello','La fecha de vencimiento']),('Mi orden para desmaquillarme',['Ojos primero','Labios','Rostro','Jabón suave','Hidratante']),('Primera cosmetiquera: compra en este orden',['Bálsamo','Corrector','Pestañina','Rubor','Brillo o labial']),('Orden para maquillarte los ojos',['Cejas','Sombra','Delineador','Rizador','Pestañina']),('Revisa tu cosmetiquera hoy',['Bota lo vencido','Lava las brochas','Tapa bien los labiales','Limpia el espejo','Anota lo que falta']),('Maquillaje para un paseo',['Protector solar primero','BB cream o base ligera','Pestañina a prueba de agua','Bálsamo de labios','Papeletas antigrasa'])]
def t_lista():
    g,l=R.choice(LISTAS);ganchos.append(g);return 'lista-'+re.sub(r'\W+','-',g.lower())[:28].strip('-'),guion({'t':'gancho','foto':foto(),'txt':g},{'t':'lista','titulo':g,'items':l},{'t':'cierre','txt':'Guárdalo. ¿Qué le agregas?'}),f"{g} 📝\n\nGuárdalo. ¿Qué le falta a la lista? 👇\n\nTienda de Medellín: {WEB}\n\n{TAG('#makeuptips','#Colombia')}"
# De cada 14: 3 kits, 2 marcas, 2 para adivinar, 2 A o B, 2 de un producto, 1 regalo, y tonos, consejos o listas en el resto
TURNO=[t_elige,t_kit,t_tip,t_adivina,t_uno,t_marca,t_tonos,t_kit,t_adivina,t_elige,t_lista,t_marca,t_uno,t_regalo]
# ───── 3D: horas impares. Horas pares: con fotos ─────
COL=dict(nude='#B9715F',durazno='#EE8263',fucsia='#CE3A78',rojo='#B3121F');I3='Ilustración 3D: el empaque real puede ser distinto.'
def m3(p):
    """modelo 3D genérico del producto, o None si no hay uno que le corresponda"""
    n=p['n'].lower();ojo=re.search('ceja|carbón|plumón',n);c=COL.get(p.get('s'),'#EE8263')
    if re.search('postizas|encrespador|papeletas|llavero|borla|set |kit|labial y|bb cream|dije|hidratante|fijador|encrespador',n):return None
    if 'pestañina' in n:return 'pestanina','#17131A'
    if re.search('lápiz|plumón',n):return 'lapiz','#5A3A2E' if 'ceja' in n else '#17131A' if ojo else c
    if 'brocha' in n:return 'brocha','#7A4A3A'
    if re.search('contorno en barra|bronzer|base en barra',n):return None
    if re.search('cushion|compacto|rubor en polvo|satinado',n):return 'compacto','#E2B08E' if re.search('cushion|compacto',n) else c
    if re.search('polvo suelto|en crema|en gelatina',n):return 'tarro','#F0D2BE' if 'traslúcido' in n or 'mini polvo' in n else '#F3B6BE' if 'rosado' in n else c
    if 'labial en barra' in n:return 'labial',c
    if re.search('base|foundation|foundation',n):return 'frasco','#DDAA85'
    if re.search('corrector|contorno',n):return 'gloss','#D7A27C' if 'corrector' in n else '#9A5F42'
    if re.search('brillo|aceite|sérum|tinta|líquid|iluminador',n):return 'gloss','#F2C39B' if 'iluminador' in n else c
P3=[p for p in P if m3(p)];AB=[p for p in P3 if m3(p)[0] not in('lapiz','brocha')];CLAROS=['rosa','lila','coral'];TEM=['rosa','lila','coral','vino']
def ob(p,osc=False):
    m,c=m3(p);return {'modelo':m,'color':c,'estilo':R.choice([0,4,3] if osc else [0,1,2,4] if m not in('frasco','gloss') else [1,2,3])}
def e3(esc,p=None,**k):
    t=k.pop('tema',None) or R.choice(TEM if esc!='ciudad' else ['cielo','noche']);d={'t':'tres','esc':esc,'tema':t,'objs':k.pop('objs',None) or [ob(p,t in('vino',))]}
    if p:d['id']=p['id']
    d.update(k);return d
def pide(p):return f"{p['b']}, {p['n']}: {plata(p['p'])}, más envío. Pide por WhatsApp desde {WEB}. {I3}"
def d3_gigante():
    p=esc([p for p in P3 if m3(p)[0] in('labial','pestanina','gloss','lapiz','frasco')]);q={'labial':'labial','pestanina':'pestañina','gloss':'maquillaje','lapiz':'lápiz','frasco':'base'}[m3(p)[0]];o=ob(p,True)
    g=di(['¿Y si tu {q} fuera del tamaño de un edificio?' if q!='base' else '¿Y si tu base fuera del tamaño de un edificio?','Esto apareció en medio de la ciudad. En 3D, claro','Un antojo tan grande que se ve desde el metrocable','Medellín, pero con maquillaje gigante','Así de grande es tu obsesión por el maquillaje'],q=q)
    a=e3('ciudad',txt=g,b=6,objs=[o]);return '3d-gigante-'+p['id'],guion(a,e3('podio',p,b=7,sale=.2,tema=R.choice(CLAROS),objs=[o]),{'t':'cierre','b':5,'txt':'¿Lo sumas a tu bolsa?'}),f"{g} 🌆\n\n{pide(p)}\n\n¿Qué producto quieres ver gigante? 👇\n\n{TAG('#3D','#Colombia')}"
def d3_agua():
    p=esc(AB);v=plata(p['p']);g=di(['Espera la caída','Mira hasta que se abra','Cae, flota y se abre','{v} y cae así de bonito','Un segundo de calma'],v=v)
    return '3d-agua-'+p['id'],guion(e3('agua',p,txt=g,b=10),{'t':'cierre','b':5,'txt':R.choice(['¿Lo sumas a tu bolsa?','Pídelo por WhatsApp desde la página'])}),f"{g} 💧\n\n{pide(p)}\n\nEtiqueta a quien se quedaría mirándolo 👇\n\n{TAG('#3D','#satisfying')}"
def d3_abre():
    p=esc(AB);x=plata(techo(p['p']));g=di(['¿Qué hay adentro?','Ábrelo conmigo','Menos de {x} y se ve así','El sonido de abrir maquillaje nuevo','Guarda esto para tu próximo antojo'],x=x)
    return '3d-abre-'+p['id'],guion(e3('podio',p,txt=g,b=10),{'t':'cierre','b':5,'txt':R.choice(['¿Para ti o para regalar?','¿Lo sumas a tu bolsa?'])}),f"{g} ✨\n\n{pide(p)}\n\n{TAG('#3D','#Colombia')}"
def d3_adivina():
    p=esc(P3);g=di(['¿Cuánto vale? Tienes 3 segundos','Adivina el precio mientras gira','Di un número ya','¿Le atinas antes del cero?']);return '3d-adivina-'+p['id'],guion(e3('orbita',p,txt=g,b=12,cuenta=1),{'t':'cierre','b':5,'txt':R.choice(['¿Le atinaste? Comenta qué precio pensaste','¿Más caro o más barato de lo que creías?'])}),f"{g} 👀\n\n{nom(p)}, de {p['b']}. Comenta sin trampa. Pide por WhatsApp desde {WEB}. {I3}\n\n{TAG('#AdivinaElPrecio','#3D')}"
def d3_duelo():
    l=[];n=0
    while len(l)<2 and n<60:
        n+=1;a,b=R.sample(P3,2)
        if a['c']==b['c'] and abs(a['p']-b['p'])<=12000 and not {a['id'],b['id']}&{x['id'] for y in l for x in y}:l.append((a,b))
    if len(l)<2:return None
    g=di(['¿A o B? En 3D','Solo uno se va contigo','Escoge antes de que se abran','Una sola compra: ¿cuál?']);tm=R.sample(CLAROS,2);es=[{'t':'tres','esc':'duelo','tema':tm[i],'objs':[ob(a),ob(b)],'ids':[a['id'],b['id']],'b':7} for i,(a,b) in enumerate(l)];es[0]['txt']=g
    return '3d-duelo-'+l[0][0]['c'],guion(*es,{'t':'cierre','b':5,'txt':'Comenta tus dos letras'}),f"{g} 💄\n\nEscribe tus dos letras y etiqueta a quien siempre escoge lo contrario. Pide por WhatsApp desde {WEB}. {I3}\n\n{TAG('#AoB','#3D')}"
def d3_tonos():
    g,l=R.choice(TONOS);l=R.sample(l,3);g=di(['Un trazo, tres tonos','¿Cuál trazo es el tuyo?','Tres colores en tres segundos','El sonido es relajante. ¿Y el color?'][:3]);tm=R.choice(CLAROS)
    return '3d-tonos-'+re.sub(r'\W+','-',l[0][0].lower()),guion(*[dict(e3('trazo',objs=[{'modelo':'labial','color':x[1],'estilo':0}],tema=tm,b=5),tono=x[0],**({'txt':g} if i==0 else {})) for i,x in enumerate(l)],{'t':'cierre','b':5,'txt':'Comenta tu tono y pruébate más en la página'}),f"{g} 💋\n\nComenta el tuyo: {', '.join(x[0].lower() for x in l)}. En {WEB} te pruebas colores en pantalla. Tonos de referencia, hechos en 3D.\n\n{TAG('#labiales','#3D')}"
def d3_kit():
    cs=R.sample(['labios','rostro','ojos','mejillas'],3);ps=[esc([p for p in P3 if p['c']==c]) for c in cs]
    if len({m3(p)[0] for p in ps})<2:return None
    t=sum(p['p'] for p in ps);x=plata(techo(t));g=di(['3 cosas por menos de {x}','{x} dan para esto','Arma tu kit con {x}'],x=x);tm=R.sample(TEM,3);es=[e3(e,p,b=6,suma=1,tema=k) for e,p,k in zip(R.sample(['agua','podio','orbita'],3),ps,tm)]
    es[0].pop('suma');es[0].update(txt=g,sale=.55,b=8);return '3d-kit-'+'-'.join(p['id'] for p in ps)[:40],guion(*es,{'t':'total'},{'t':'cierre','b':5,'txt':'¿Qué le cambiarías al kit?'}),f"{g} ✨\n\n{', '.join(tipo(p).lower() for p in ps)[:1].upper()+', '.join(tipo(p).lower() for p in ps)[1:]}. Los 3 por {plata(t)}, más envío. Pide por WhatsApp desde {WEB}. {I3}\n\n{TAG('#3D','#Colombia')}"
TURNO3=[d3_gigante,d3_agua,d3_adivina,d3_tonos,d3_abre,d3_duelo,d3_kit]
cal=json.load(open(A+'/videos/calendario.json',encoding='utf8'));Z=D.timezone(D.timedelta(hours=-5))
if '--desde' in sys.argv:t=D.datetime.fromisoformat(sys.argv[sys.argv.index('--desde')+1]).replace(tzinfo=Z)-D.timedelta(hours=1)
else:t=max([D.datetime.fromisoformat(c['cuando']) for c in cal]+[D.datetime.now(Z)])
ocup={c['cuando'][:13] for c in cal};nuevos=[];i=sum('-3d-' not in c['video'] for c in cal);i3=sum('-3d-' in c['video'] for c in cal);fallos=0
solo='3d' if '--3d' in sys.argv else 'foto' if '--foto' in sys.argv else ''
def sigue(t):
    while True:
        t=(t+D.timedelta(hours=1)).replace(minute=0,second=0,microsecond=0)
        if 8<=t.hour<=21 and t.isoformat()[:13] not in ocup and (not solo or (t.hour%2==1)==(solo=='3d')):return t
while len(nuevos)<N and fallos<4000:
    ts=sigue(t);d3=ts.hour%2==1;f=TURNO3[i3%7] if d3 else TURNO[i%len(TURNO)];r=f()
    if r:
        e=r[1]['escenas'];ids=sorted(x for s in e for x in ([s['id']] if 'id' in s else s.get('ids',[])));k=(e[1]['t']+(e[0].get('esc') or '')+':'+','.join(ids)) if ids else 'x:'+json.dumps(e[1:-1],ensure_ascii=False,sort_keys=True)
    if not r or k in usados:
        fallos+=1
        if fallos%60==0:i3+=d3;i+=not d3
        continue
    usados.add(k);i3+=d3;i+=not d3;num+=1;t=ts
    n=f'{num:03}-'+unicodedata.normalize('NFD',r[0]).encode('ascii','ignore').decode().strip('-');nuevos.append({'cuando':t.isoformat(),'video':n,'texto':r[2],'programado':False})
    if not probar:json.dump(r[1],open(f'{A}/videos/{n}.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
if not probar:
    cal=sorted(cal+nuevos,key=lambda c:c['cuando']);json.dump(cal,open(A+'/videos/calendario.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
for c in nuevos:print(c['cuando'][:16],c['video'],'|',c['texto'].split('\n')[0])
