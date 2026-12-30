from pathlib import Path
import os,json,gzip,csv,statistics as st,datetime as dt,collections,math
os.chdir(Path(__file__).parent)
def save(file,rows):
 with open(file+'.csv','w',encoding='utf-8-sig',newline='') as f:csv.writer(f).writerows(rows)
p=Path('Noviembre')
a=json.loads(Path('RepartoMR.json').read_text())['data']
daily={dt.datetime.fromtimestamp(x['time'],dt.timezone.utc).date():float(x['creator_revenue']) for x in a}
assert sorted(daily)==[dt.date(2025,12,1)+dt.timedelta(days=i) for i in range(365)]
m=collections.Counter()
for day,v in sorted(daily.items()):m[day.strftime('%Y-%m')]+=v
fx=.9*.984
rows=[['mes','fondo_USD','pct100','pct800','neto_065','neto_010','disponibilidad_teorica','pendiente_al_cierre_065_EUR']]
for month,v in m.items():
 end=max(x for x in daily if str(x).startswith(month))
 pending=sum(value for d,value in daily.items() if d<=end and max(x for x in daily if str(x)[:7]==str(d)[:7])+dt.timedelta(days=60)>end)
 rows.append([month,round(v,2),round(10100/(v*fx),5),round(80100/(v*fx),5),round(v*fx*.0065-1,2),round(v*fx*.001-1,2),end+dt.timedelta(days=60),round(pending*.0065*.9,2)])
save('MesesMR',rows)
v=[r[4] for r in rows[1:]]
print('fondo',sum(m.values()),'neto',st.mean(v),st.median(v),min(v),max(v),sum(x>=800 for x in v),'min trim',min(sum(v[i:i+3]) for i in range(10)),'saldo max',max(x[-1] for x in rows[1:]))
print('reparto diario y 7 dias min EUR antes de comisiones',min(daily.values())*.0065*.9,min(sum(list(dict(sorted(daily.items())).values())[i:i+7]) for i in range(359))*.0065*.9)
h={x['project_id']:x for f in p.glob('pag*.json.gz') for x in json.load(gzip.open(f))['hits']}
b={x['id']:x for f in (p/'estados').glob('*.txt') for x in json.loads(f.read_text())['data']}
u={i:d for i,d,_ in csv.reader((p/'AntiguedadMR.tsv').open(),delimiter='\t')}
assert h.keys()==b.keys() and set(x['author_id'] for x in h.values())==u.keys()
r=[['id','creacion','aprobacion','dias_cuenta','autor','organizacion','monetizacion','descargas','versiones']]
for i,x in sorted(h.items()):
 d=x['date_created'][:10]; y=b[i];age=(dt.date.fromisoformat(d)-dt.date.fromisoformat(u[x['author_id']])).days
 r.append([i,d,y['approved'][:10] if y['approved'] else '',age,x['author_id'],int(bool(y['organization'])),y['monetization_status'],x['downloads'],len(y['versions'])])
save('CohorteMR',r)
print('edad negativa',sum(x[3]<0 for x in r[1:]))
def stats(name,a):
 s=sorted([x[7] for x in a],reverse=True)
 return [name,len(a),len(set(x[4] for x in a)),sum(s),st.median(s),s[0],round(100*sum(s[:10])/sum(s),2),sum(x>=1000 for x in s),sum(x>=10000 for x in s),sum(x>=100000 for x in s),st.median(x[8] for x in a)]
a=r[1:];mon=[x for x in a if x[6]=='monetized']; solo=[x for x in mon if not x[5]]
s=[['grupo','n','autores','descargas','mediana','max','pct10primeros','n1000','n10000','n100000','mediana_versiones'],stats('total',a),stats('monetizado',mon),stats('sin_organizacion',solo)]
for label,pred in [('recientes',lambda x:0<=x[3]<=30),('anteriores',lambda x:x[3]>30)]:
 v=[x for x in solo if pred(x)]
 s.append(stats(label,v))
 first={}
 for x in sorted(v,key=lambda x:(x[1],x[0])):first.setdefault(x[4],x)
 s.append(stats(label+'_uno_por_autor',list(first.values())))
save('ResumenMR',s)
for x in s:print(x)
# Prueba de calendario. Empezar cada escenario con el importe indicado y sin saldo previo.
for fixed in (0,30):
 for bank in (1250,2000):
  cash=bank
  series=[['mes','banca','fijo','acumulado_neto_mes','liberado_teorico','caja_sin_retiradas','saldo_si_retira_800_desde_primer_mes']]
  for n,x in enumerate(rows[1:],1):
   pay=sum(y[4] for y in rows[1:] if y[6].isoformat()[:7]==x[0])
   cash+=pay-fixed
   series.append([x[0],bank,fixed,round(x[4]-fixed,2),round(pay,2),round(cash,2),round(cash-n*800,2)])
  save('DisponibilidadMR'+str(bank)+'f'+str(fixed),series)
recent=[x for x in solo if 0<=x[3]<=30]
lead=max(recent,key=lambda x:x[7])
print('estacional',lead,'cuota',lead[7]/sum(x[7] for x in recent))
print('sin principal',stats('sin principal',[x for x in recent if x[4]!=lead[4]]))
bounds=[['mes','max_100','max_800','neto_065_fijo30','neto_065_fx080']]
for k,v in m.items():
 bounds.append([k,math.floor(v*fx/101),math.floor(v*fx/801),round(v*fx*.0065-31,2),round(v*.80*.984*.0065-1,2)])
save('LimitesMR',bounds)
print(bounds)
