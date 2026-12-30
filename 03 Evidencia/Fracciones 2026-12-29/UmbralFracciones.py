from pathlib import Path
import csv
from fractions import Fraction as F
from math import ceil
d=Path(__file__).parent
with (d/'CasosFracciones.csv').open(encoding='utf-8-sig') as f:
    x=next(r for r in csv.DictReader(f) if r['identificador']=='IPDN')
assert int(x['extra_dtc'])+int(x['extra_registro'])==34162
n=int(x['antiguas'])
with (d/'UmbralFracciones.csv').open('w',newline='',encoding='utf-8') as f:
    w=csv.writer(f)
    w.writerow(['banca_eur','precio_ajustado_eur_sup','ventaja_bruta_eur','eventos_100','eventos_800','perdida_total_compra_eur','limite_10pct_eur'])
    for b in (1250,2000):
        for p in (2,5,10,20):
            delta=p*F(n-1,n)
            w.writerow([b,p,round(float(delta),4),ceil(100/delta),ceil(800/delta),round(p/n,4),b//10])
