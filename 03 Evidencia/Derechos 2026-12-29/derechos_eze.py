from decimal import Decimal as D
from math import lcm
from pathlib import Path
import csv
root = Path(__file__).resolve().parent
assert '49 derechos' in (root/'1139.txt').read_text(encoding='utf8')
r = lcm(49,50)
n = r//49*10
strike = D('0.0647')
terp = D('0.0781')
with (root/'EscenariosEZE.csv').open('w',newline='',encoding='utf8') as f:
 w=csv.writer(f)
 w.writerow('banca derecho_hipotetico costes_parciales acciones importe_derechos desembolso_total resultado_TERP perdida_caida15pct venta_para100 venta_para800'.split())
 for b in (1250,2000):
  for d in map(D,('0','0.002','0.003')):
   for c in (4,54):
    lots = int((b-c)//(r*d+n*strike))
    m=lots*n
    cost=m*strike+lots*r*d+c
    w.writerow([b,d,c,m,lots*r*d,cost,m*terp-cost,cost-m*terp*D('0.85'),round((cost+100)/m,8),round((cost+800)/m,8)])
