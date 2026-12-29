#!/usr/bin/env python3
"""Cambia la música de los videos ya hechos sin volver a dibujarlos. Uso: python3 sonido.py 2026-12-29T15:30 (desde esa fecha del calendario)"""
import json,os,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
os.chdir(os.path.dirname(os.path.abspath(__file__)));red=set(sys.argv[2:]);L=[]
for x in json.load(open('videos/calendario.json',encoding='utf8')):
    v=x['video'];p=f'videos/{v}.json'
    if x['cuando']<sys.argv[1]:continue
    if not os.path.exists(p) or 'escenas' not in json.load(open(p,encoding='utf8')):print('formato viejo, se deja igual:',v);continue
    if os.path.exists(f'videos/{v}.mp4'):L.append(v)
def h(v):r=subprocess.run([sys.executable,'viral.py',f'videos/{v}.json',f'videos/{v}.mp4']+([] if v in red else ['--solo-musica']),capture_output=True,text=True);return v,r.returncode,(r.stdout+r.stderr)[-200:]
with ThreadPoolExecutor(2) as X:R=list(X.map(h,L))
print(len(R),'listos; con falla:',[r for r in R if r[1]])
