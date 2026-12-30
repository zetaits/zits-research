from decimal import Decimal as D
from pathlib import Path
import csv
path=Path(__file__).resolve().parent
fx=D('1.1733') # BOE-A-2026-8938, 22-04-2026
limit=D('2000')
with (path/'PruebaMargenIBKR.csv').open('w',encoding='utf-8',newline='') as f:
    w=csv.writer(f)
    w.writerow(['EUR','USD_por_EUR','USD','diferencia_USD','minimo_EUR_redondeado','cambio_minimo_USD_por_EUR','supera_minimo'])
    for b in (1250,2000):
        w.writerow([b,fx,b*fx,b*fx-limit,round(limit/fx,2),limit/b,b*fx>=limit])
