#!/usr/bin/env python3
"""Pone tonos reales y referencia de fábrica en catalogo.json. Uso: python3 tonos.py
T[id] = (referencia de fábrica o "", [tonos con su número tal como los nombra la marca], cómo se llama la opción).
Solo se agrega una lista vista en la página de la marca o en varias tiendas. Si no hay lista, el producto queda en "Tono a elegir por WhatsApp" y la clienta escribe el tono."""
import json,os,re
A=os.path.dirname(os.path.abspath(__file__));F=A+'/catalogo.json'
n=lambda p,a,b:[f'{p}{i:02}' for i in range(a,b+1)]
T={
'bl-base':('BL-F1205',['01 Light','02 Natural Beige','2.5 Light Neutral','03 Nude','04 Almendra','4.2 Neutral Beige','4.5 Neutral Medium','4.8 Vainilla','05 Medium Beige','06 Sand','6.5 Golden Tan','07 Honey','7.5 Medium Deep','08 Cocoa','09 Capuchino']),
'bl-corrector':('BL-B1010',['00 Light','01 Natural','02 Beige','03 Vainilla','04 Ivory','4.5 Olive Beige','05 Espresso','5.5 Desert','06 Orange','07 Rosé','08 Cocoa','09 Lila']),
'bl-jelly':('BL-BS0069',['01 Sonrojadita','02 Bonitica','03 Coquetica']),
'rr-base':('',['Chantilly 10','Pudín 20','Castaña 20','Almendra 30','Miel 30','Ben Casado 40','Café con Leche 40','Caramelo 50','Avellana 70','Capuchino 10','Coco Quemado 20','Canela 60','Cookie 60','Chocolate de Leche 80','Cacao 90']),
'rr-blush':('',['Caramel Candy','Pumpkin Cake','Sweet Peach','Strawberry Pie','Bubblegum']),
'rr-barra':('HB-M300',['FS10','FS20','FS30','FS50']),
'rr-lipoil':('CE-8221',['Naranja','Uva','Menta','Manzana verde','Sandía','Fresa','Lychee'],'Aroma'),
'tr-bb':('BB01',n('Tono ',1,7)),
'tr-holo':('BHG1893',n('Tono ',1,4)),
'tr-aura':('BAT2272',n('Tono ',1,6)),
'tr-magic':('C05',n('Tono ',0,10)),
'tr-sun':('ILS1473',['Surtido (2 dorados)']),
'tr-sombra':('SLH1660',['Surtido (de oro rosa a dorado)']),
'at-lapiz':('',['Pale Pink','Cool Wood','Nude Dark','Goji Berry','Clear Wine','Dark Sand','Sunrise']),
'at-lipoil':('',['Cherry Glaze','Candy Glaze','Cherry Bliss','Deep Plum','Sugar Kiss','Candy Pink','Soft Red']),
'at-gloss':('',['Coral Haze','Coco','Cool Ice','Bright Pink','Shell Coral']),
'at-click':('',['Pizzazz','Burnt Sienna','Indian Red','Opal','Cocoa','Mahogany','Melon','Amber','Bittersweet','Mulberry','Mauvelous']),
'at-corrector':('',['Cut Crease','Neutralizer','Vanilla','Nude','Beige','Cinnamon','Maple','Caramel','Cacao']),
'at-rubor':('',['Russet Orange','Chili & Hot','Flirty']),
'at-bronzer':('',['Terranova','Tosted Coconut']),
'at-ruborpolvo':('',['Dusty Rose','Salmon','Peach Melba','Pink Pearl']),
'mo-juicy':('',['200 Transparente','201 Rosa','202 Naranja','203 Clara','204 Rosa','205 Marrón','206 Marrón','207 Rojo','208','209']),
'mo-cheeks':('',['Gali','Mare','Salo','Anto','Eva']),
'mo-lapiz':('',['Zoe','Maka','Moca','Dore','Baies','Rouge','Brise','Eclat']),
'mo-humide':('',['100','200','250','300','350','400','500','550','600','700','750','800','850']),
'mo-glowrubor':('',['1.0 Guayaba','1.5 Durazno','2.0 Acai','2.5 Tamarindo','3.0 Pitaya']),
'mo-browset':('',['01 Brown','02 Auburn','03 Chestnut','04 Medium Brown']),
'ak-serum':('',['01 Glass','02 Rosario','03 Rosewood','04 Toffee','05 Espresso']),
'ak-gloss':('',['01 Diva (rosado)','02 Kim (rojo)','03 Angel (transparente)']),
'ak-base':('',['00 Anne','01 Katy','02 Taylor','03 Dua','04 Selena','05 Eva','06 Naomi']),
'vo-base':('H5609',['Arena','Avellana','Bronce','Canela','Gitano','Natural','Trigo']),
'sg-bloom':('',['Love Cake','Float On','Hush Hush','Devoted','Risky Business','Rose Ritual','Birthday Suit','Petal Talk']),
'sg-sculpt':('',['Soft Tan','Tawny Amber']),
'sg-jam':('',['Watermelon Candy','Scarlet Sunset','Rose Meadow','Afternoon Peach']),
'sg-solippy':('',['But First Coffee','Misty Rose','Mojave','Brazen','Neutral','Toasted','Concrete Jungle','Purple Smoke','Momojo','City Nights','Crimson']),
'sg-glam101':('',['Deep Caramel','Soft Chai','Warm Nutmeg','Macaron','Berry Whip','Cherry Fudge','Praline Pie']),
'sg-polvo':('',['Translucent','Bisque','Natural Linen','Smooth Sand','Toasted Almond','Cocoa Loco','Bubblegum']),
}
t=open(F,encoding='utf8').read();c=0
for i,v in T.items():
    m=re.search(r'^  (\{"id":"%s".*?\})(,?)$'%re.escape(i),t,re.M)
    if not m:print('no está',i);continue
    p=json.loads(m[1]);r,l=v[0],v[1]
    if r:p['r']=r
    if l:p['t']=[[x,''] for x in l]
    if len(v)>2:p['o']=v[2]
    p['t']=p.pop('t')
    t=t.replace(m[0],'  '+json.dumps(p,ensure_ascii=False,separators=(',',':'))+m[2]);c+=1
json.loads(t);open(F,'w',encoding='utf8').write(t);P=json.loads(t)['productos']
print(c,'con tonos;','faltan:',[p['id'] for p in P if not p.get('ag') and re.match('(Tono|Versión) a elegir',p['t'][0][0])])
