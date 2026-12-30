from pathlib import Path
from statistics import median
from datetime import date
from collections import Counter
import csv,os,math
os.chdir(Path(__file__).parent)
def save(name,rows):
 with open(name+'.csv','w',encoding='utf-8-sig',newline='') as f:csv.writer(f).writerows(rows)
data={}
for file in sorted(Path('.').glob('Captura*.tsv')):
 for i,url,title,day,p,cert,lot in csv.reader(file.open(encoding='utf-8-sig'),delimiter='\t'):
  k=url.split('/')[4]
  if k in data:
   assert data[k][2:4]==(date.fromisoformat(day),float(p))
   if data[k][4] or not cert:continue
  kind='BN' if lot=='BN' else 'WA'
  ref='G9' if 'Griffey' in title else ('J10' if 'PSA 10' in title else 'J9')
  if any(t in title for t in ['AUTO','Star','(pd)']):ref='excluido'
  data[k]=(kind,ref,date.fromisoformat(day),float(p),cert,lot,url)
save('LotesCustodia',[['canal','grupo','fecha','usd','cert','lote','url']]+sorted(data.values()))
print(Counter(x[:2] for x in data.values()))
sales=[x for x in data.values() if x[0]=='BN' and x[1]!='excluido']
wa=sorted(x for x in data.values() if x[0]=='WA' and x[1]!='excluido' and x[2]<date(2026,12,1))
print('sin certificado',sum(not x[4] for x in wa))
out=[['ref','fecha','precio','cert','mediana','tope','senal','BN_primera_fecha','BN_mediana','mismo_cert','dias_mismo']]
signals=[]
for _,g,d,p,c,l,u in wa:
 prior=sorted({x[2] for x in wa if x[1]==g and 0<(d-x[2]).days<=90})[-3:]
 ref=median(median(x[3] for x in wa if x[1]==g and x[2]==day) for day in prior) if len(prior)==3 else None
 ok=ref is not None and p<=.8*ref
 if ok:signals.append((d,l,p,c))
 future=sorted(x for x in sales if x[1]==g and 14<=(x[2]-d).days<=35)
 first=future[0][2] if future else None
 match=next((x for x in future if c and x[4]==c),None)
 out.append([g,d,p,c,ref,.8*ref if ref else None,int(ok),first,median(x[3] for x in future if x[2]==first) if first else None,match[3] if match else None,(match[2]-d).days if match else None])
save('SenalesCustodia',out)
print('evaluables',sum(x[4]!=None for x in out[1:]),'senales',signals)
for x in out[1:]:
 if x[6] or x[9]:print(x)
# Una entrada por fecha por orden de lote. Una unica salida por fecha.
sc=[['banca_eur','fecha','cert','usd_con_puja','fecha_proxy','venta_proxy','saldo_eur','resultado_parcial_eur','estres_30_eur','perdida_total_eur']]
for bank in (1250,2000):
 cash=bank
 seen=set();used=set()
 for day,lot,p,c in sorted(signals):
  if day in seen:continue
  seen.add(day)
  cost=(p+12)*1.029*.9
  if cash<cost:continue
  cash-=cost
  y=next(x for x in out if x[3]==c)
  if not y[7] or y[7] in used:raise ValueError('No reutilizar ventas')
  used.add(y[7])
  value=y[8]*.94*.9
  sc.append([bank,day,c,p+12,y[7],y[8],round(cash,2),round(value-cost,2),round(p*.7*.94*.9-cost,2),round(-cost,2)])
 s=sc[-2:]
 print(bank,s,'neto',round(sum(x[7] for x in s)-45,2),'estres',round(sum(x[8] for x in s)-45,2))
save('CajaCustodia',sc)
for p in (516,528):
 for f in (.06,.12):
  m=625*(1-f)-p*1.029
  print(p,f,m,m-50,[math.ceil((g/.9+50)/m) if m>0 else None for g in (100,800)])
