import os,csv,datetime as dt,statistics as st,math
from pathlib import Path
os.chdir(Path(__file__).parent)
def save(file,rows):
 with open(file+'.csv','w',encoding='utf-8-sig',newline='') as f:csv.writer(f).writerows(rows)
a={}
for file in sorted(Path('.').glob('Pujas*.tsv')):
 for num,i,title,end,bid,price,url in csv.reader(file.open(encoding='utf-8-sig'),delimiter='\t'):
  row=(title,dt.date.fromisoformat(end),float(price),i,url)
  if i in a:assert row==a[i]
  a[i]=row
r=[x for x in a.values() if '2026-01-01'<=str(x[1])<='2026-11-30']
print(len(a),len(r),len(set(x[0] for x in r)))
def step(p):
 return next(inc for boundary,inc in [(10,1),(50,2.5),(100,5),(500,10),(1000,20),(2500,25),(5000,50),(math.inf,100)] if p<boundary)
out=[['titulo','compra','salida','dias','n1','n2','mediana1','mediana2','margen_sin_IVA_GBP','margen_incremento_IVA_GBP','coste_EUR','perdida_rebaja20_EUR']]
for title in sorted(set(x[0] for x in r)):
 d=sorted(set(x[1] for x in r if x[0]==title))
 for start,end in zip(d,d[1:]):
  gap=(end-start).days
  if not 14<=gap<=62:continue
  t1,t2=[[x[2] for x in r if x[0]==title and x[1]==day] for day in (start,end)]
  p,q=st.median(t1),st.median(t2)
  cost=(p+step(p))*(1+.15*1.21)+7*1.21
  out.append([title,start,end,gap,len(t1),len(t2),p,q,round(q-p*1.15-7,3),round(q-cost,3),round(cost*1.17,2),round((cost-p*.8)*1.17,2)])
save('ComparacionesWH',out)
for ix in [8,9]:
 v=[x[ix] for x in out[1:]]
 print(len(v),sum(x>0 for x in v),st.median(v),min(v),max(v))
print([x for x in out[1:] if x[8]>0])
print(len(set(x[0] for x in out[1:])))
for b in (1250,2000):
 v=[x for x in out[1:] if x[10]<=b]
 print(b,len(v),sum(x[11]>b*.1 for x in v),sum(x[10]<=b*.1 for x in v))
sales=set()
for file in sorted(Path('.').glob('Vendidos*.tsv')):
 for num,title,end,price,src in csv.reader(file.open(encoding='utf-8-sig'),delimiter='\t'):
  if '2026-01-01'<=end<='2026-11-30':sales.add((title,dt.date.fromisoformat(end),float(price)))
print('Sold',len(sales))
comp=[out[0]]
for title in sorted(set(x[0] for x in sales)):
 d=sorted(set(x[1] for x in sales if x[0]==title))
 for start,end in zip(d,d[1:]):
  gap=(end-start).days
  if not 14<=gap<=62:continue
  t1,t2=[[x[2] for x in sales if x[0]==title and x[1]==day] for day in (start,end)]
  p,q=st.median(t1),st.median(t2)
  cost=(p+step(p))*(1+.15*1.21)+7*1.21
  comp.append([title,start,end,gap,len(t1),len(t2),p,q,round(q-p*1.15-7,3),round(q-cost,3),round(cost*1.17,2),round((cost-p*.8)*1.17,2)])
save('VentasWH',comp)
for ix in [8,9]:
 v=[x[ix] for x in comp[1:]]
 print(len(v),sum(x>0 for x in v),st.median(v),min(v),max(v))
print([x for x in comp[1:] if x[9]>0])
print(len(set(x[0] for x in comp[1:])))
for b in (1250,2000):
 v=[x for x in comp[1:] if x[10]<=b]
 print(b,len(v),sum(x[11]>b*.1 for x in v),sum(x[10]<=b*.1 for x in v))
