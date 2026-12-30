from decimal import Decimal as D
import csv
from pathlib import Path
with Path(__file__).with_name('EscalaStock.csv').open('w',encoding='utf8',newline='') as f:
 w=csv.writer(f)
 w.writerow('banca_eur tipo eur_usd fijo_eur objetivo_eur licencias por_activo_100 bruto_usd neto_operativo_eur caja_si_retencion_total_30'.split())
 for b in (1250,2000):
  for tipo in ['grande','ejemplo']:
   for fx,fix in [('0.90',0),('0.80',30)]:
    for obj in [100,800]:
     n=0
     bruto=D(0)
     while bruto*D(fx)*D('.97')-fix<obj:
      bruto+=D('0.99') if tipo=='ejemplo' else D('0.33' if n<1000 else '0.36' if n<10000 else '0.38')
      n+=1
     w.writerow([b,tipo,fx,fix,obj,n,n/100,bruto,bruto*D(fx)*D('.97')-fix,bruto*D(fx)*D('.97')*D('.70')-fix])
