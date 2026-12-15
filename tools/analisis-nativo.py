#!/usr/bin/env python3
"""Cruza palabras clave cortas/largas con el rendimiento nativo por red.
Entrada: data/nativo-AAAA-MM-DD-videos.csv (una fila por video y red). Salida: ...-palabras.csv
Uso: python3 tools/analisis-nativo.py AAAA-MM-DD
Regla: con n < 4 por palabra no se decide nada (columna 'decidible')."""
import sys,re,itertools,unicodedata,pandas as pd
f=sys.argv[1]; d=pd.read_csv(f'data/nativo-{f}-videos.csv')
STOP=set('a al ante con de del el en es esa ese este esta la las lo los le les me mi no o para por que se sin su sus tu tus un una unas uno unos y ya te ti mas como antes despues hay cuando'.split())
def norm(t):
    t=unicodedata.normalize('NFC',str(t).lower()); return re.findall(r'[a-záéíóúüñ0-9]+',t)
def claves(t):
    w=norm(t); s=set()
    quita=lambda x:''.join(c for c in unicodedata.normalize('NFD',x) if unicodedata.category(c)!='Mn')
    for n in (1,2,3,4,5):
        for i in range(len(w)-n+1):
            g=w[i:i+n]
            if quita(g[0]) in STOP or quita(g[-1]) in STOP: continue
            s.add((' '.join(g),n))
    return s
out=[]
for red,g in d.groupby('red'):
    for campo in ('gancho_o_titulo','descripcion','hashtags'):
        x=g[g[campo].notna()]
        if len(x)<4: continue
        idx={}
        for i,t in x[campo].items():
            ks=[(h,1) for h in re.findall(r'#\w+',t)] if campo=='hashtags' else claves(t)
            for k in set(ks): idx.setdefault(k,[]).append(i)
        for (p,n),ii in idx.items():
            if len(ii)<3: continue
            a=x.loc[ii]; b=x.drop(ii)
            r=dict(red=red,campo=campo,palabra=p,longitud='corta' if n<=2 else 'larga',n=len(a),decidible='sí' if len(a)>=4 and len(b)>=4 else 'no',
                   vis_mediana=a.vis.median(),vis_mediana_resto=b.vis.median())
            for c in ('tiempo_medio_s','pct_medio_visto','pct_entero','busqueda_vis','me_gusta'):
                if a[c].notna().any(): r[c]=round(a[c].mean(),2); r[c+'_resto']=round(b[c].mean(),2) if len(b) else None
            out.append(r)
o=pd.DataFrame(out).sort_values(['red','campo','n'],ascending=[True,True,False]); o.to_csv(f'data/nativo-{f}-palabras.csv',index=False); print(len(o))
