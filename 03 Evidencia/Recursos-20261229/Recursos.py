import csv,json,statistics as st
from pathlib import Path
import os
os.chdir(Path(__file__).parent)
def read(name): return json.loads(Path(name+'.json').read_bytes())
d=read('trends')
rows=[]
for day,scope,status in read('consultas'):
 if status!=200:continue
 a=read(day+'-'+scope)
 def tb(k):return sum(x[k] for x in a.values())/1e12
 s=tb('storage_total_bytes')
 e=tb('bandwidth_bytes_downloaded')
 n=d['nodes']['active']['US1'][d['days'].index(day)]
 for bank in [1250,2000]:
  for price in [1052.91,500]:
   units=int(bank//price)
   gross=units*20*(1.35+e/s)
   cost=units*0.008*720*0.2
   rows.append([day,scope,s,e,tb('bandwidth_bytes_uploaded'),n,bank,price,units,gross,cost,gross-cost,gross-cost-units*price/60])
with open('EscenariosStorj.csv','w',newline='') as f:
 w=csv.writer(f)
 w.writerow('fecha serie TB_logicos TB_salida30 TB_entrada30 activos_US1 banca precio discos bruto energia operativo tras_amortizacion'.split())
 w.writerows(rows)
for r in rows[::4]:print(r[0],r[1],*[round(v,2) if v else '-' for v in r[2:6]+r[11:]])
for scope in ['data','data-public']:
 for bank in [1250,2000]:
  for price in [1052.91,500]:
   a=[r[11] for r in rows if r[1]==scope and r[6:8]==[bank,price]]
   print(scope,bank,price,*[round(x,2) for x in [st.mean(a),st.median(a),min(a),max(a),st.mean(a)-price*(bank//price)/60]],sum(x>=800 for x in a))
with open('EscenariosPawns.csv','w',newline='') as f:
 w=csv.writer(f)
 w.writerow(['banca','GB_mes','bruto_USD','comision','caja_paridad_EUR'])
 for b in [1250,2000]:
  for g in [0,25,48,700,800/0.192]:
   v=g*0.2
   fee=max(0.25,v*0.04) if v>=5 else 0
   w.writerow([b,g,v,fee,v-fee])
