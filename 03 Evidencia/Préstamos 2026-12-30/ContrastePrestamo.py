"""Recuento local de cambios de tarifa. No supone ejecución ni continuidad."""
import csv
from collections import defaultdict
from datetime import datetime
from pathlib import Path
from statistics import median

root = Path(__file__).resolve().parent
series = defaultdict(list)
with (root/'VentanasCTB.csv').open(encoding='utf-8') as f:
    for t, stamp, fee, stock in list(csv.reader(f))[1:]:
        series[t].append((datetime.fromisoformat(stamp),float(fee),int(stock)))
assert len(series) == 5
with (root/'SensibilidadPrestamo.csv').open('w',newline='',encoding='utf-8') as f:
    w = csv.writer(f,lineterminator='\n')
    w.writerow(['simbolo','n','intervalo_h','min_pct','mediana_pct','max_pct','ultimo_pct',
                'min_disponible','max_disponible','banca','fraccion_expuesta','fraccion_asignada',
                'dias','ingreso_ilustrativo_antes_de_gastos','perdida_si_precio_cae_15pct'])
    for t, data in sorted(series.items()):
        data.sort()
        assert len(set(d for d,_,_ in data)) == len(data) == 15
        fees = [x[1] for x in data]
        units = [x[2] for x in data]
        stats = [t,len(data),round((data[-1][0]-data[0][0]).total_seconds()/3600,2),
                 min(fees),median(fees),max(fees),fees[-1],min(units),max(units)]
        print(*stats)
        for bank in (1250,2000):
            for fraction in (1,0.1):
                for allocation in (1,0.5,0.1,0):
                    for days in (1,7,30):
                        # Supuesto favorable de tasa fija, sin costes externos ni variación de divisa.
                        income = bank*fraction*allocation*median(fees)/100*0.5*days/360
                        w.writerow(stats+[bank,fraction,allocation,days,round(income,2),
                                          round(bank*fraction*0.15,2)])
for bank in (1250,2000):
    print('Banca',bank,'tasa bruta anual para 100/800 al mes con asignación plena y reparto 50%',
          [round(goal*12*2*100/bank,2) for goal in (100,800)])
print('EZGO, cambio entre cierres del 24 y 28 de diciembre, %',round((3.75/4.41-1)*100,3))
