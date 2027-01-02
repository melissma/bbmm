#!/usr/bin/env python3
"""Arma guiones y textos distintos para los reels de cada hora, y los agrega a videos/calendario.json.
Uso: python3 fabrica.py CUANTOS [--desde 2026-12-30T14:00] [--probar] [--real | --foto]
Horas impares: textura real (real.py). Horas pares: los de siempre. --real o --foto llena solo unas u otras.
Lee catalogo.json (nunca usa agotados), revisa videos/*.json para no repetir la misma combinación y reparte
las fechas cada hora de 8:00 a 21:00 de Bogotá, después de lo último del calendario. Después: python3 render.py"""
import unicodedata,json,glob,random,re,sys,os,datetime as D
A=os.path.dirname(os.path.abspath(__file__));N=int(sys.argv[1]);probar='--probar' in sys.argv
C=json.load(open(A+'/catalogo.json',encoding='utf8'))['productos'];CV=('labios','mejillas','rostro','ojos','brochas');P=[p for p in C if not p.get('ag') and not p.get('off') and p['p'] and p['c'] in CV]
de={p['id']:p for p in P};plata=lambda n:'$'+f'{n:,}'.replace(',','.');nom=lambda p:p['n'].split(',')[0];tipo=lambda p:(p['n'].split(',')+[''])[1].strip() or nom(p)
usados=set();num=0;ganchos=[]
for f in sorted(glob.glob(A+'/videos/[0-9]*.json')):
    g=json.load(open(f,encoding='utf8'));num=max(num,int(os.path.basename(f)[:3]));ho=os.path.basename(f)[4:-5]
    if g.get('firma'):usados.add(g['firma']);ganchos.append(g['escenas'][0].get('txt',''));continue
    e=g.get('escenas',[]);ids=sorted({x for s in e for x in ([s['id']] if 'id' in s else s.get('ids',[]))});usados.add(((e[1]['t']+('cuenta' if e[0].get('cuenta') else '')) if len(e)>1 else '')+':'+','.join(ids) if ids else 'x:'+json.dumps(e[1:-1],ensure_ascii=False,sort_keys=True))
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
ESTILOS=['funk','palmas','nocturno','regueton'];_m=R.randrange(4)
def guion(*e):
    # la música rota para que dos seguidos no suenen igual (ver musica.py)
    global _m;_m+=1;m=ESTILOS[_m%4];return {'bpm':R.choice({'funk':[122,124,126],'palmas':[122,124,126],'nocturno':[112,116,118],'regueton':[108,112,114]}[m]),'semilla':R.randrange(1,9999),'musica':m,'escenas':list(e)}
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
# ───── Textura real: horas impares. Horas pares: los de siempre ─────
# Tomas de fotos macro reales (fotos/r-*.jpg): foto, inicio y fin de la cámara [x, y, ancho]
TM=dict(
 labial=[['r-labial',[.5,.36,.95],[.5,.27,.62]],['r-naranja',[.55,.42,.75],[.45,.5,.55]],['r-rojo',[.45,.28,.9],[.55,.62,.62]],['r-trazos',[.5,.62,.62],[.56,.58,.45]],['r-mezcla',[.3,.5,.55],[.45,.72,.55]]],
 gloss=[['r-gota',[.4,.35,.75],[.42,.37,.48]],['r-morado',[.7,.42,.72],[.72,.42,.5]],['r-amarillo',[.68,.2,.55],[.72,.13,.42]],['r-gloss',[.48,.36,.92],[.46,.33,.55]],['r-labios',[.6,.36,.8],[.64,.33,.55]],['r-trazos',[.5,.52,.7],[.45,.5,.48]],['r-labios',[.35,.4,.62],[.32,.34,.5]]],
 rubor=[['r-coral',[.5,.42,.95],[.5,.36,.6]],['r-coral',[.45,.3,.6],[.55,.34,.48]],['r-mezcla',[.62,.5,.72],[.7,.6,.5]],['r-mezcla',[.6,.42,.6],[.66,.42,.45]],['r-polvos',[.42,.3,.6],[.36,.27,.45]],['r-mezcla',[.75,.72,.5],[.62,.45,.55]]],
 pestana=[['r-mascara',[.55,.42,.92],[.52,.42,.55]],['r-pestana',[.55,.36,.85],[.6,.3,.55]],['r-mascara',[.68,.36,.6],[.5,.46,.5]]],
 ojos=[['r-mascara',[.62,.38,.75],[.66,.36,.5]],['r-sombra',[.5,.42,.9],[.5,.42,.52]],['r-mascara',[.5,.44,.6],[.6,.38,.55]]],
 sombra=[['r-sombra',[.5,.42,.92],[.52,.42,.5]],['r-polvos',[.35,.55,.62],[.3,.6,.46]],['r-polvos',[.7,.4,.6],[.75,.43,.45]],['r-polvos',[.6,.7,.62],[.66,.74,.46]]],
 brillo=[['r-morado',[.75,.24,.6],[.78,.2,.42]],['r-mezcla',[.5,.3,.7],[.48,.26,.5]],['r-polvos',[.32,.55,.6],[.28,.6,.45]],['r-sombra',[.5,.42,.7],[.5,.44,.46]]],
 lapiz=[['r-trazos',[.5,.62,.62],[.56,.58,.45]],['r-trazos',[.45,.4,.6],[.5,.45,.46]],['r-trazos',[.5,.52,.7],[.45,.5,.48]]],
 polvo=[['r-brocha',[.55,.4,.95],[.55,.36,.74]],['r-polvos',[.42,.3,.72],[.38,.27,.46]],['r-polvos',[.35,.55,.6],[.3,.6,.46]]],
 ceja=[['r-sombra',[.52,.32,.8],[.55,.28,.52]],['r-sombra',[.62,.26,.52],[.5,.24,.45]]],
 brocha=[['r-brocha',[.55,.4,.95],[.55,.36,.74]],['r-brochas',[.4,.4,.8],[.3,.34,.55]],['r-coral',[.5,.42,.9],[.5,.38,.6]],['r-sombra',[.4,.5,.85],[.32,.5,.52]],['r-polvos',[.6,.7,.7],[.65,.74,.48]],['r-sombra',[.5,.42,.6],[.5,.43,.45]]])
def tr(p):
    """textura real que corresponde al tipo de producto, o None"""
    n=p['n'].lower()
    if re.search('rubor líquido|limpia|shampoo|jabón|organizador|depilador|(sérum|suero).*pestañas|postizas|encrespador|papeletas|llavero|borla|fijador de maquillaje|bb cream|base|foundation|cushion|corrector|contorno|bronzer|traslúcido|translúcido|hidratante|bálsamo|rubor en crema|rubor en gelatina|esponja',n):return None
    for k,r in [('ceja','ceja'),('pestañina','pestana'),('^lápiz de labios|, lápiz de labios|delineador de labios','lapiz'),('labial','labial'),('plumón|carbón','ojos'),('sombra','sombra'),('iluminador','brillo'),('rubor','rubor' ),('brocha|pinceles','brocha'),('polvo','polvo'),('brillo|aceite|sérum|tinta|glitter','gloss')]:
        if re.search(k,n):return 'brocha' if re.search('brocha|pinceles',n) else r
PR=[p for p in P if tr(p)]
_uf=[]
def tomas(k,b,n=9):
    l=TM[k][:];R.shuffle(l);l.sort(key=lambda x:_uf[::-1].index(x[0]) if x[0] in _uf else 99,reverse=True);o=[];[o.append(x) for x in l if x[0] not in [y[0] for y in o]];o=(o+[x for x in l if x not in o])[:min(n,len(b),len(l))];_uf.extend(x[0] for x in o);del _uf[:-8];o=[x for i,x in enumerate(o) if i==0 or x!=o[i-1]];return [[*o[i%len(o)],b[i]] for i in range(len(b))]
def sig(p):return f"{p['b']}, {p['n']}: {plata(p['p'])}, más envío. Pide por WhatsApp desde {WEB}. {ILU}"
def r_cerca():
    p=esc(PR);g=di(['De cerca todo cambia','Acércate más','Sube el brillo de tu pantalla','El color se entiende así, de cerca','Textura primero, precio después','Para verlo dos veces','Míralo sin afán','Así se ve de cerca','Pausa aquí un segundo']);x=R.choice([[3,3,4],[2,3,4],[2,2,2,4]]);t=tomas(tr(p),x);k=len(t)-1
    return 'real-cerca-'+p['id'],guion({'t':'real','tomas':t[:k],'txt':g},{'t':'real','tomas':t[k:],'id':p['id'],'sale':.08},{'t':'cierre','b':5,'txt':R.choice(['¿Lo sumas a tu bolsa?','¿Para ti o para regalar?','Pídelo por WhatsApp desde la página'])}),f"{g} 👀\n\n{sig(p)}\n\n{TAG('#'+(QUE.get(p['c']) or 'accesorios'),'#Colombia')}"
def r_adivina():
    p=esc(PR);tt=tomas(tr(p),[2,2,2,5]);tt=[[*tt[(i+1)%4][:3],x[3]] for i,x in enumerate(tt)] if tt[0][0]=='r-labial' else tt;g=di(['Adivina el precio en 3 segundos','¿Cuánto pagarías?','Di un número antes del cero','¿Más o menos de $30.000?','¿Cuánto le pones?','Tu primer número es el que vale']);return 'real-adivina-'+p['id'],guion({'t':'real','tomas':tt,'txt':g,'id':p['id'],'cuenta':1},{'t':'cierre','b':5,'txt':R.choice(['¿Le atinaste? Comenta qué precio pensaste','¿Más caro o más barato de lo que creías?'])}),f"{g} 👀\n\n{nom(p)}, de {p['b']}. Comenta sin trampa. Pide por WhatsApp desde {WEB}. {ILU}\n\n{TAG('#AdivinaElPrecio','#Colombia')}"
def r_kit():
    cs=R.sample(['labios','ojos','mejillas','rostro','brochas'],3);ps=[[p for p in PR if p['c']==c] for c in cs]
    if not all(ps):return None
    ps=[esc(x) for x in ps];ks=[tr(p) for p in ps]
    if len(set(ks))<3:return None
    t=sum(p['p'] for p in ps);x=plata(techo(t));g=di(['3 cosas por menos de {x}','Con {x} armas esto','Tu kit por menos de {x}','Labios, ojos y piel: menos de {x}' if set(cs)=={'labios','ojos','mejillas'} else 'Arma tu kit con {x}'],x=x);a=tomas(ks[0],[3])
    return 'real-kit-'+'-'.join(p['id'] for p in ps)[:36],guion({'t':'real','tomas':a,'txt':g},*[{'t':'real','tomas':tomas(k,[2,3]),'id':p['id'],'suma':1} for k,p in zip(ks,ps)],{'t':'total'},{'t':'cierre','b':5,'txt':R.choice(['¿Qué le cambiarías al kit?','Arma tu bolsa y pide por WhatsApp'])}),f"{g} ✨\n\n{'; '.join(p['b']+' '+nom(p)+' '+plata(p['p']) for p in ps)}. Los 3 por {plata(t)}, más envío. Pide por WhatsApp desde {WEB}. {ILU}\n\n{TAG('#MaquillajeEconomico','#Colombia')}"
VOTO=[('¿Qué brocha se te gasta primero?',[('La del rubor','r-coral',[.5,.42,.95],[.5,.36,.62]),('La del polvo','r-brocha',[.55,.4,.95],[.55,.36,.76]),('La de los ojos','r-sombra',[.5,.42,.85],[.5,.43,.52])]),('Tu color para enero',[('Rojo','r-rojo',[.45,.3,.9],[.5,.5,.6]),('Naranja','r-naranja',[.6,.36,.75],[.5,.42,.55]),('Rosado','r-gloss',[.48,.36,.85],[.46,.33,.55])]),('¿Qué te retocas en el baño?',[('Los labios','r-labios',[.6,.36,.8],[.64,.33,.55]),('Las pestañas','r-pestana',[.55,.36,.85],[.6,.3,.55]),('El rubor','r-mezcla',[.65,.5,.7],[.7,.58,.5])]),('¿Cuál te maquilla más rápido?',[('Brocha','r-brocha',[.55,.4,.95],[.55,.36,.76]),('Brillo','r-morado',[.7,.42,.72],[.72,.42,.52]),('Pestañina','r-mascara',[.55,.42,.9],[.52,.42,.58])]),('¿Labio con brillo o mate?',[('Mucho brillo','r-gota',[.4,.35,.75],[.42,.37,.5]),('Mate','r-rojo',[.45,.3,.9],[.5,.5,.6]),('Brillo suave','r-gloss',[.48,.36,.85],[.46,.33,.55])]),('¿Qué rubor te pones hoy?',[('Coral en polvo','r-coral',[.5,.42,.95],[.5,.36,.62]),('Rosado partido','r-polvos',[.42,.3,.62],[.38,.27,.44]),('Durazno','r-mezcla',[.65,.5,.7],[.7,.58,.5])]),('¿Cuál textura te tienta más?',[('Cremosa','r-trazos',[.5,.6,.6],[.55,.56,.45]),('Polvo','r-polvos',[.42,.3,.62],[.38,.27,.45]),('Con brillo','r-mezcla',[.5,.3,.7],[.48,.26,.5])]),('¿Qué te maquillas primero?',[('Ojos','r-sombra',[.5,.42,.9],[.5,.42,.55]),('Labios','r-gloss',[.48,.36,.9],[.46,.33,.6]),('Mejillas','r-mezcla',[.65,.5,.7],[.7,.58,.5])]),('Si solo pudieras llevar uno',[('Labial','r-labial',[.5,.36,.95],[.5,.27,.62]),('Pestañina','r-mascara',[.55,.42,.9],[.52,.42,.58]),('Sombra','r-polvos',[.33,.55,.62],[.3,.6,.46])]),('¿Qué labios usas hoy?',[('Rojo mate','r-rojo',[.45,.3,.9],[.5,.5,.6]),('Con brillo','r-labios',[.6,.36,.8],[.64,.33,.55]),('Naranja vivo','r-naranja',[.6,.36,.75],[.5,.42,.55])]),('¿Cuál color de sombra?',[('Dorado','r-polvos',[.35,.55,.62],[.3,.6,.44]),('Rosado','r-polvos',[.42,.3,.62],[.38,.27,.44]),('Ciruela','r-polvos',[.6,.7,.62],[.66,.74,.44])]),('¿Cuál pones en tu 2027?',[('Labio rojo','r-labial',[.5,.32,.8],[.5,.25,.55]),('Ojo dorado','r-sombra',[.5,.42,.85],[.5,.43,.5]),('Labio jugoso','r-gloss',[.48,.36,.85],[.46,.33,.55])])]
def r_voto():
    g,l=R.choice(VOTO);ganchos.append(g);return 'real-voto-'+re.sub(r'\W+','-',l[0][0].lower()),guion({'t':'real','tomas':[[l[0][1],l[0][2],l[0][3],3]],'txt':g},*[{'t':'real','tomas':[[f,a,b,4]],'num':str(i+1),'nom':x,'sale':.04} for i,(x,f,a,b) in enumerate(l)],{'t':'cierre','b':5,'txt':'Comenta 1, 2 o 3'}),f"{g} 💄\n\n1. {l[0][0]}\n2. {l[1][0]}\n3. {l[2][0]}\n\nComenta tu número. Tienda de Medellín: {WEB}. {ILU}\n\n{TAG('#makeup','#Colombia')}"
def r_marca():
    b=R.choice(sorted({p['b'] for p in PR}));l=[p for p in PR if p['b']==b]
    if len({tr(p) for p in l})<3:return None
    ps=R.sample(l,3)
    if len({tr(p) for p in ps})<3:return None
    t=sum(p['p'] for p in ps);g=di(['3 de {b} por {t}','Empieza con {b} por {t}','{b}: 3 que van juntos','Tu primer pedido de {b} por {t}'],b=b,t=plata(t));return 'real-marca-'+re.sub(r'\W','',b.lower()),guion({'t':'real','tomas':tomas(tr(ps[0]),[3]),'txt':g},*[{'t':'real','tomas':tomas(tr(p),[2,3]),'id':p['id'],'suma':1} for p in ps],{'t':'total'},{'t':'cierre','b':5,'txt':'¿Cuál ya probaste de la marca?'}),f"{g} 💕\n\n{'; '.join(nom(p)+' '+plata(p['p']) for p in ps)}. Los 3 por {plata(t)}, más envío. Pide por WhatsApp desde {WEB}. {ILU}\n\n{TAG('#'+re.sub('[^A-Za-z0-9]','',b),'#Colombia')}"
TURNO3=[r_cerca,r_kit,r_voto,r_adivina,r_cerca,r_marca,r_adivina]
sys.path.insert(0,A);import campana;gus=set()  # cada guion se vuelve historia: emoción, precio, la página en el celular y la caja en la puerta
cal=json.load(open(A+'/videos/calendario.json',encoding='utf8'));Z=D.timezone(D.timedelta(hours=-5))
if '--desde' in sys.argv:t=D.datetime.fromisoformat(sys.argv[sys.argv.index('--desde')+1]).replace(tzinfo=Z)-D.timedelta(hours=1)
elif '--real' in sys.argv or '--foto' in sys.argv:t=D.datetime.now(Z)+D.timedelta(hours=6)  # llena primero las horas libres de su tipo, sin dejar huecos
else:t=max([D.datetime.fromisoformat(c['cuando']) for c in cal]+[D.datetime.now(Z)])
ocup={c['cuando'][:13] for c in cal};nuevos=[];i=sum('-real-' not in c['video'] for c in cal);i3=sum('-real-' in c['video'] for c in cal);fallos=0
solo='real' if '--real' in sys.argv else 'foto' if '--foto' in sys.argv else ''
def sigue(t):
    while True:
        t=(t+D.timedelta(hours=1)).replace(minute=0,second=0,microsecond=0)
        if 8<=t.hour<=21 and t.isoformat()[:13] not in ocup and (not solo or (t.hour%2==1)==(solo=='real')):return t
while len(nuevos)<N and fallos<4000:
    ts=sigue(t);d3=ts.hour%2==1;f=TURNO3[i3%7] if d3 else TURNO[i%len(TURNO)];r=f()
    if r:
        e=r[1]['escenas'];ids=sorted({x for s in e for x in ([s['id']] if 'id' in s else s.get('ids',[]))});k=(e[1]['t']+('cuenta' if e[0].get('cuenta') else '')+':'+','.join(ids)) if ids else 'x:'+json.dumps(e[1:-1],ensure_ascii=False,sort_keys=True)
    if not r or k in usados:
        fallos+=1
        if fallos%60==0:i3+=d3;i+=not d3
        continue
    usados.add(k);i3+=d3;i+=not d3;num+=1;t=ts
    n=f'{num:03}-'+unicodedata.normalize('NFD',r[0]).encode('ascii','ignore').decode().strip('-');q_,tx_=campana.historia(n,r[1],num,gus);q_['campana']=1;q_['firma']=k;r=(r[0],q_,tx_);nuevos.append({'cuando':t.isoformat(),'video':n,'texto':r[2],'programado':False})
    if not probar:json.dump(r[1],open(f'{A}/videos/{n}.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
if not probar:
    cal=sorted(cal+nuevos,key=lambda c:c['cuando']);json.dump(cal,open(A+'/videos/calendario.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
for c in nuevos:print(c['cuando'][:16],c['video'],'|',c['texto'].split('\n')[0])
