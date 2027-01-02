#!/usr/bin/env python3
"""Para los días en que la tarea no tiene la carpeta de la tienda. Uso:
  python3 fabrica.py 7 --real && python3 sin_pagina.py && TIENDA=$PWD/utileria python3 render.py
Cambia, en los guiones del calendario que aún no tienen .mp4, la escena "tienda" (graba la página real) por "chat" (el mensaje de ejemplo).
utileria/img tiene lo mínimo para dibujar: el trazo de labial (recortado de fotos/r-trazos.jpg) y piezas vacías para la mesa."""
import json,os
A=os.path.dirname(os.path.abspath(__file__));n=0
for c in json.load(open(A+'/videos/calendario.json',encoding='utf8')):
    f=f"{A}/videos/{c['video']}.json"
    if c['programado'] or not os.path.exists(f) or os.path.exists(f[:-5]+'.mp4'):continue
    g=json.load(open(f,encoding='utf8'));E=[];hecho=False
    for s in g['escenas']:
        if s['t']!='tienda':E.append(s);continue
        if not hecho and '-voto-' not in c['video'] and '-tonos-' not in c['video']:E.append({'t':'chat','ids':s['ids'][:3],'b':5})
        hecho=True
    if hecho:g['escenas']=E;json.dump(g,open(f,'w',encoding='utf8'),ensure_ascii=False,indent=1);n+=1
print(n,'guiones sin la página')
