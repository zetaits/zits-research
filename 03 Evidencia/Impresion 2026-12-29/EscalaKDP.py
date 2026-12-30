from pathlib import Path
import csv
def ceildiv(x,y):return (x+y-1)//y
with Path(__file__).with_name('EscenariosKDP.csv').open('w',encoding='utf-8',newline='') as f:
 w=csv.writer(f)
 w.writerow('banca_eur precio_cent regalia_cent fijo_eur devolucion_pct unidades_100 unidades_800 reversos_sobre_limite_inicial saldo_dos_meses_cent'.split())
 for b in (1250,2000):
  for p in (998,1000,1200):
   r=(p*(50 if p<999 else 60))//100-205
   for fijo,dev in ((0,0),(50,10)):
    u=[ceildiv((o+fijo)*10000,r*(100-dev)) for o in (100,800)]
    w.writerow([b,p,r,fijo,dev,*u,b*10//r+1,2*u[1]*r*(100-dev)//100])
