import csv
from pathlib import Path
from math import ceil
root=Path(__file__).resolve().parent
with (root/'CompraPLC.csv').open(encoding='utf-8-sig') as f:
 rows=list(csv.DictReader(f,delimiter=';'))
 print(len(rows),sum(r['orden_publica_utilizable']=='sí' for r in rows))
with (root/'RiesgoPLC.csv').open('w',newline='',encoding='utf-8') as f:
 out=csv.writer(f)
 out.writerow(['banca_eur','perdida_max_inicial_eur','vueltas_mes','margen_sobre_coste_pct','resultado_eur','vueltas_para_100','vueltas_para_800'])
 for bank in (1250,2000):
    risk=bank//10
    for cycles in [1,4,12]:
        for pct in [10,20,40]:
            unit=risk*pct/100
            out.writerow([bank,risk,cycles,pct,round(cycles*unit,2),ceil(100/unit),ceil(800/unit)])
