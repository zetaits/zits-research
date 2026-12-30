"""Sensibilidad sobre distribuciones publicadas, sin cotizaciones ni órdenes."""
from pathlib import Path
from decimal import Decimal as D
from statistics import median
import csv

root = Path(__file__).resolve().parent
with (root/'DistribucionesMes.csv').open(encoding='utf-8') as f:
    rows = [(m,t,D(total),D(unit)) for m,t,total,unit in list(csv.reader(f))[1:]]
assert len(set((m,t) for m,t,_,_ in rows)) == len(rows) == 26
assert len(set(t for m,t,_,_ in rows)) == 25
for month in sorted(set(r[0] for r in rows)):
    data = [(total,unit) for m,t,total,unit in rows if m==month]
    amounts = sorted(x[1] for x in data)
    print(month,len(data),sum(x[0] for x in data),min(amounts),median(amounts),max(amounts))
print('Solape',set(t for m,t,_,_ in rows if m=='2026-10') &
      set(t for m,t,_,_ in rows if m=='2026-11'))
with (root/'EscenariosCalendario.csv').open('w',encoding='utf-8',newline='') as f:
    w = csv.writer(f,lineterminator='\n')
    w.writerow(['mes','catalogo','precio_supuesto','banca','titulos','distribucion_neta_estimada',
                'coste_salida_pct','saldo_operacion','titulos_necesarios_100','titulos_necesarios_800'])
    for month,title,_,gross in rows:
        for price in map(D,('5','15','30')):
            # Capitalización por título igual al precio de entrada. Tasa máxima prorrateada.
            fee = min(gross*D('0.08'),price*D('0.005'))
            net = gross-fee
            for bank in (1250,2000):
                n = int(bank//price)
                for drop in (0,5,10,20):
                    margin = net-price*drop/100
                    need = [int((D(goal)/margin).to_integral_value(rounding='ROUND_CEILING'))
                            if margin>0 else 'sin margen' for goal in (100,800)]
                    w.writerow([month,title,price,bank,n,round(net*n,2),drop,round(margin*n,2),*need])
for price in (5,15,30):
    print('Precio',price,'2.000 euros, liquidaciones que alcanzan 100/800 en escenarios individuales')
    with (root/'EscenariosCalendario.csv').open(encoding='utf-8') as f:
        subset = [r for r in csv.DictReader(f) if int(r['precio_supuesto'])==price and r['banca']=='2000']
    for drop in ('0','5','10','20'):
        money = [D(r['saldo_operacion']) for r in subset if r['coste_salida_pct']==drop]
        print(drop,max(money),sum(v>=100 for v in money),sum(v>=800 for v in money))
