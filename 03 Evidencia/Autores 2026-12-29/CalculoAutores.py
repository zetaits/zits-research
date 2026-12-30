from pathlib import Path
import csv,math
d=Path(__file__).parent
with (d/'DatosAutores.csv').open(encoding='utf-8-sig') as f:
 rows=list(csv.DictReader(f))
a,b,c,delta,total,grupo,*_= [float(r['valor']) for r in rows]
print('Variación atribuida %',100*(c/a-1),'grupo redondeado %',grupo*100/total)
with (d.parent/'Generadores 2026-12-29'/'EscalaModelos.csv').open(encoding='utf-8-sig') as f:
 r=next(r for r in csv.DictReader(f) if float(r['precio_USD'])==17.4 and int(r['venta_referida'])==5)
with (d/'SensibilidadAutores.csv').open('w',encoding='utf-8',newline='') as f:
 w=csv.writer(f)
 w.writerow(['ventas_base','volumen_relativo','ventas_esperadas','neto_escenario_EUR','base_para_100','base_para_800'])
 m=float(r['esperado_EUR'])
 for n in (16,100):
  for factor in (1,1+delta/100):
   w.writerow([n,factor,round(n*factor,2),round(n*factor*m-30,2),*[math.ceil((obj+30)/(factor*m)) for obj in (100,800)]])
