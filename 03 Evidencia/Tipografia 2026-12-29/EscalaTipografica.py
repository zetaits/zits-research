import csv,json,statistics,collections
from decimal import Decimal as D,ROUND_CEILING
from pathlib import Path
p=Path(__file__).parent
rows=json.loads((p/'TiposObservados.json').read_text('utf-8-sig'))
assert len(set(x[0] for x in rows))==len(rows)
prices=[D(r[3]) for r in rows]
mid=statistics.median(prices)
print(len(rows),min(prices),mid,max(prices),collections.Counter(r[4] for r in rows),collections.Counter(r[2] for r in rows))
def ceil(d):return int(d.to_integral_value(rounding=ROUND_CEILING))
with (p/'EscalaTipografica.csv').open('w',encoding='utf8',newline='') as f:
 w=csv.writer(f)
 w.writerow('banca_eur precio_usd eur_por_usd fijo_eur regalia_eur licencias_paypal licencias_giro licencias_100 licencias_800'.split())
 for b in (1250,2000):
  for precio in (D(30),D(21),mid):
   for cambio,fijo in [(D('.90'),0),(D('.80'),30)]:
    usd=precio/2
    reg=usd*cambio*D('.97')
    w.writerow([b,precio,cambio,fijo,reg,ceil(25/usd),ceil(200/usd),ceil((100+fijo)/reg),ceil((800+fijo)/reg)])
