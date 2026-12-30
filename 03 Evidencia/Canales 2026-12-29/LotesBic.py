from pathlib import Path
import gzip,math,csv,requests,bs4,os,re
os.chdir(Path(__file__).parent)
def save(file,rows):
 with open(file+'.csv','w',encoding='utf-8-sig',newline='') as f:csv.writer(f).writerows(rows)
url='https://papeleriagarrido.es/brand/22-bic'
rows=[['pagina','url','ean_en_url','oferta_EUR','pvp_equilibrio_estandar','pvp_equilibrio_paquete']]
a=1/1.21-.15
for i in range(1,5):
 path=Path('BicGarrido'+('' if i==1 else str(i))+'.html.gz')
 if not path.exists():
  r=requests.get(url,timeout=15);r.raise_for_status();path.write_bytes(gzip.compress(r.content))
 soup=bs4.BeautifulSoup(gzip.decompress(path.read_bytes()),'html.parser')
 for art in soup.select('article'):
  link=art.select_one('a')['href']
  e=re.search(r'(\d{13})\.html',link)
  c=float(art.select_one('.price').text.split('€')[0].strip().replace(',','.'))
  rows.append([i,link,e[1] if e else '',c,*[math.ceil(100*(c/1.21+.85+t*1.02)/a)/100 for t in (3.26,3.95)]])
 nxt=soup.select_one('a.next')
 if not nxt:break
 url=nxt['href']
save('CribaBic',rows)
print(len(rows)-1,len(set(x[2] for x in rows[1:] if x[2])),sum(x[3]>=10 for x in rows[1:]))
rows=[['banca','pvp','gestion_base','entrada','almacen','margen','uds100','uds800','uds_caja','resultado_una_vuelta','pvp100_vuelta','pvp800_vuelta','uds_perdida_total_sin_iva_recuperado']]
for b in (1250,2000):
 for p in (29.95,29.95*.9):
  for t in (3.26,3.95):
   for entrada,almacen in [(0,0),(.5,.197*.065*.02*52.20)]:
    cost=18.46/1.21+.85+t*1.02+entrada+almacen
    m=p*a-cost
    cash=18.46+(.85+entrada+almacen)*1.21
    n=math.floor((b-39*1.21)/cash)
    rows.append([b,round(p,4),t,entrada,round(almacen,6),round(m,6),*[math.ceil((g+39)/m) if m>0 else 'NA' for g in (100,800)],n,round(m*n-39,2),*[math.ceil((cost+(g+39)/n)/a*100)/100 for g in (100,800)],math.floor((b*.1-39*1.21)/cash)])
save('VueltaBic',rows)
for row in rows:print(row) if row[1]==29.95 else None
