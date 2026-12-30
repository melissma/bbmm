#!/usr/bin/env python3
"""Revisa catalogo.json y vuelve a escribir productos.js. Uso: python3 taller/respaldo.py"""
import json,os
A=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));t=open(A+'/catalogo.json',encoding='utf8').read();j=json.loads(t);ids=[p['id'] for p in j['productos']]
assert len(set(ids))==len(ids),'id repetido'
for p in j['productos']:
    assert set(p)<={'id','b','n','x','c','p','ag','off'},('dato de más (este archivo es público)',p);assert isinstance(p['p'],int) and p['p']>=1000,p;assert p['c'] in {c[0] for c in j['categorias']},p
for k in j['planes']:assert all(i in ids for i,_ in k['items']),k
open(A+'/productos.js','w',encoding='utf8').write('// Respaldo del catálogo. La página lee primero catalogo.json\nwindow.CATALOGO='+json.dumps(j,ensure_ascii=False)+';\n');print(len(ids),'productos, todo bien')
