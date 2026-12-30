import csv,re,statistics,collections,math
from datetime import datetime
def rows(f):
 with open(f+'.csv',encoding='utf8') as fp:return list(csv.DictReader(fp))
with open('EtiquetasMRG1.csv',encoding='utf8') as f: info={l[0]:l[1:3] for l in csv.reader(f)}
awards=rows('PremiosUI')
assert len(awards)==len(info)==27
users=collections.Counter()
usd=[];hrs=[]
for r in awards:
 u,v=re.fullmatch(r'@(\S+) has been awarded \$(\d+)',r['premio_bot']).groups()
 users[u]+=int(v)
 usd.append(int(v))
 start,end=map(datetime.fromisoformat,info[r['url']])
 hrs.append((end-start).total_seconds()/3600)
paid=[int(re.search(r'Total paid \$(\d+)',a['registro'])[1]) for a in rows('ContrasteUI')]
print('Premios',sum(usd),'mediana',statistics.median(usd),'usuarios',users,'horas calendario mediana',statistics.median(hrs))
print('Octubre anuncios',sum(usd[:4]),'pagados registrados',sum(paid),paid)
for b in (1250,2000):
 for goal in (100,800):
  n=math.ceil(goal/(statistics.median(usd)*.9))
  print(b,goal,n,'max minutos por acierto incl. fallos con 60 horas',60*60/n)
