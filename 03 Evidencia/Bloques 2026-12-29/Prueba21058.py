import csv,json
from pathlib import Path
p=Path(__file__).parent
d=json.loads((p/'Guia21058.json').read_text('utf-8-sig'))
unidades,completo=int(d['agregados'][1]),float(d['agregados'][4])
for mes,rows in d['meses'].items():
 q=sum(int(z[0]) for z in rows)
 print(mes,len(rows),q,sum(int(n)*float(v) for n,_,v in rows)/q)
assert unidades==50 and completo==117.55
with (p/'Salida21058.csv').open('w',encoding='utf8',newline='') as f:
 w=csv.writer(f)
 w.writerow('banca_eur precio_usd compra_eur uds_caja uds_estres merma_unit_eur margen_unit_eur margen_lote_eur max_compra_neta_100 max_compra_neta_800'.split())
 for b in (1250,2000):
  for precio in (completo,130.44,83.78,157.31):
   compra=d['euros_iva']
   neto=compra/1.21
   cobro=precio*.9*.97
   n=int(b/compra)
   w.writerow([b,precio,compra,n,int(.10*b/compra),neto,round(cobro-neto,4),round(n*(cobro-neto),2),round(cobro-100*6/unidades,2),round(cobro-800*6/unidades,2)])

