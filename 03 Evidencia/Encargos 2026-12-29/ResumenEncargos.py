from pathlib import Path
import math,csv,json,os
os.chdir(Path(__file__).parent)
def save(file,rows):
 with open(file+'.csv','w',encoding='utf-8-sig',newline='') as f:csv.writer(f).writerows(rows)
r=[['caso','cantidad_propuestas_visibles','incluye_bot','help_wanted','retirada','apunte_revisor']]
for x in json.loads(Path('ComentariosUI.json').read_text(encoding='utf-8-sig')):
 n=x['url'].split('/')[-1]
 ev=json.loads((Path('Corte')/(n+'.json')).read_text())
 assert not ev['mas']
 labels=[next((d for d,e,t in ev['eventos'] if e==kind and t.lower()=='help wanted'),'') for kind in ('labeled','unlabeled')]
 r.append([n,len(x['propuestas']),int(any(z[2]=='Melvin' for z in x['propuestas'])),*labels,int(any('Reviewer:' in z[2] or 'Contributor+:' in z[2] for z in x['pagos']))])
save('EtiquetasEncargos',r)
print(len(r)-1,sum(x[1] for x in r[1:]),sum(x[2] for x in r[1:]),sum(bool(x[3]) for x in r[1:]),sum(x[5] for x in r[1:]))
a=[['banca','retencion_regresion','comision','objetivo','trabajos','neto','horas_por_trabajo_a_60h']]
for b in (1250,2000):
 for penalty in (0,.5):
  for fee in (0,.15):
   for g in (100,800):
    margin=250*(1-penalty)*(1-fee)
    n=math.ceil((g/.9+.99)/margin)
    a.append([b,penalty,fee,g,n,round((n*margin-.99)*.9,2),round(60/n,2)])
save('EconomiaEncargos',a)
