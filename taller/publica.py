#!/usr/bin/env python3
"""Pasa a catalogo.json lo que Miguel Ángel tiene en su panel, sin costos.
Uso: python3 taller/publica.py productos.jsonl   (lo que guarda db_list de la colección productos con as_file)
Después: python3 taller/respaldo.py. Escribe también publicados.json con el campo "pub" que hay que poner en cada documento."""
import json,os,sys
A=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));F=A+'/catalogo.json';j=json.load(open(F,encoding='utf8'));K=['b','n','x','c','p','ag','off'];cat=[c[0] for c in j['categorias']];R=[]
for l in open(sys.argv[1],encoding='utf8'):
    if l.strip().startswith('{'):
        d=json.loads(l)
        if 'data' in d:R.append(d)
assert len(R)>=20,'faltan productos: lee todas las páginas de db_list'
R.sort(key=lambda d:(cat.index(d['data']['c']),d['data'].get('orden',999)));sal=[];pub=[]
for d in R:
    p=d['data'];q={k:p.get(k,0) for k in K};viejo=p.get('pub') or {}
    if q!={k:viejo.get(k,0) for k in K}:pub.append({'id':d['id'],'version':d['version'],'pub':q});print('cambia',d['id'],viejo.get('p'),'->',q['p'],'agotado' if q['ag'] else '','fuera' if q['off'] else '')
    if q['off'] and not viejo:continue
    assert isinstance(q['p'],int) and 1000<=q['p']<=9000000,(d['id'],q['p']);sal.append({'id':d['id'],**{k:q[k] for k in K if q[k]}})
ids={p['id'] for p in sal}
for i in {i for k in j['planes'] for i,_ in k['items']}-ids:raise SystemExit('Un plan usa un producto que ya no está: '+i)
j['productos']=sal;json.dump(j,open(F,'w',encoding='utf8'),ensure_ascii=False,indent=1);json.dump(pub,open('/home/claude/publicados.json','w'),ensure_ascii=False);print(len(sal),'productos,',len(pub),'cambios')
