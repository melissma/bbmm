#!/usr/bin/env python3
"""Hace los .mp4 que falten del calendario, dos a la vez. Uso: python3 render.py [máximo]"""
import json,os,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
A=os.path.dirname(os.path.abspath(__file__));m=int(sys.argv[1]) if len(sys.argv)>1 else 99
f=[c['video'] for c in json.load(open(A+'/videos/calendario.json',encoding='utf8')) if (not c['programado'] or '"campana"' in (open(f"{A}/videos/{c['video']}.json",encoding='utf8').read() if os.path.exists(f"{A}/videos/{c['video']}.json") else '')) and not os.path.exists(f"{A}/videos/{c['video']}.mp4")][:m]
def h(v):
    r=subprocess.run([sys.executable,A+'/viral.py',f'{A}/videos/{v}.json',f'{A}/videos/{v}.mp4'],capture_output=True,text=True);return v,r.returncode,(r.stdout+r.stderr).strip()[-160:]
with ThreadPoolExecutor(2) as x:
    for v,c,o in x.map(h,f):print('MAL' if c else 'ok',v,o,flush=True)
