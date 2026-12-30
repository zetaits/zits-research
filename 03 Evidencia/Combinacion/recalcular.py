"""Reproduce las combinaciones sin red. Python 3.10+."""
import csv,datetime as dt
from pathlib import Path
from collections import Counter
import statistics
root=Path(__file__).resolve().parent
def read(n):
 with open(root/(n+'.csv'),encoding='utf-8-sig')as f:return list(csv.reader(f,delimiter=';'))[1:]
def write(n,h,rr):
 with open(root/(n+'.csv'),'w',encoding='utf-8-sig',newline='')as f:
  w=csv.writer(f,delimiter=';');w.writerow(h.split('|'))
  for r in rr:w.writerow([format(v,'.10f').replace('.',',')if isinstance(v,float) else v for v in r])
def dec(x):return float(x.replace(',','.'))
def utc(t):return dt.datetime.fromtimestamp(t,dt.timezone.utc)
replay={r[3]:r for r in read('ConvexPrueba')}
universe=[];revised=[]
for t,b,k,c,g,v,h,w,q in read('Candidatas'):
 t,b,c,g,v,q=int(t),int(b),dec(c),dec(g),dec(v),dec(q)
 universe.append((t,b,k,c,g,v,h))
 if k=='cv' and h in replay and replay[h][8]:
  x=replay[h]
  v=(v+g)*min(1,dec(x[8])/q)-g
 if v>0:revised.append((t,b,k,c,g,v,h))
def run(source,bank,delay):
 used=[];last=-1;results=[]
 for t,b,k,c,g,v,h in sorted(source,key=lambda x:(x[0],-x[5],x[6])):
  if c+g>bank:continue
  if delay!=None:
   if b==last:continue
   used=[x for x in used if x[0]>t]
   if c+g+sum(x[1]for x in used)>bank:continue
   used.append((t+delay,c+g));last=b
  results.append([utc(t).month,t,b,k,c,g,v,h])
 return results
months=[];totals=[];book=[]
for bank in (1250,2000):
 for title,source,lag in [('Previo',universe,None),('Suma',revised,None),('60s',revised,60),('Hora',revised,3600),('Convex comprobado',[r for r in revised if r[2]!='au' and (r[2]!='cv' or r[6] in replay)],3600),('Desde 1 EUR',[r for r in revised if r[5]>=1],3600),('Sin mantenimiento', [r for r in revised if r[2]not in ('cv','au')],3600)]:
  deals=run(source,bank,lag)
  if title=='Hora':book.extend([[bank]+x for x in deals])
  arr=[]
  for m in range(1,13):
   z=Counter()
   for r in deals:
    if r[0]==m:z[r[3]]+=r[6]
   gross=sum(z.values());arr.append(gross)
   months.append([bank,title,m,*[z[k]for k in ('aave','spark','morpho','compound','liquity','cv','au')],gross,*[gross*p-30 for p in (1,.5,.25,.1)],830/gross*100 if gross else ''])
  for p in (1,.5,.25,.1):
   net=[a*p-30 for a in arr];totals.append([bank,title,p,len(deals),sum(arr),statistics.mean(net),statistics.median(net),min(net),max(net),sum(x>=800 for x in net),statistics.mean(net[:11]),sum(x>=800 for x in net[:11]),sum(sorted(arr,reverse=True)[:3])/sum(arr)*100,9960/sum(arr)*100])
write('CalendarioCombinado','Banca|Criterio|Mes|Aave|Spark|Morpho|Compound|Liquity|Convex|Aura|Total antes fijo|100%|50%|25%|10%|Captura necesaria %',months)
write('ResultadosCombinados','Banca|Criterio|Cuota|Filas|Fondo EUR|Media|Mediana|Minimo|Maximo|Meses de 800|Media enero noviembre|Meses de 800 enero noviembre|Peso tres mejores %|Captura media necesaria %',totals)
write('Turnos','Banca|Mes|Unix|Bloque|Sistema|Principal EUR|Gas EUR|Margen EUR|Tx',book)
for r in totals:
 if r[1]=='Hora' or r[2]==1:print(*[round(v,2)if isinstance(v,float)else v for v in r])
for r in months:
 if r[1]=='Hora'and r[0]==2000:print(*[round(v)if isinstance(v,float)else v for v in r])

