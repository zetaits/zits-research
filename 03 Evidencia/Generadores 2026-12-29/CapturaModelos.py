from pathlib import Path
import csv,requests,bs4,time,datetime,os,sys,json
os.chdir(Path(__file__).parent)
base=Path('IndiceModelos.tsv')
out=Path(sys.argv[1]);out.mkdir(exist_ok=False)
urls=sorted({x[1] for x in csv.reader(base.open(encoding='utf-8-sig'),delimiter='\t')})
for url in urls:
 row=dict(url=url,utc=datetime.datetime.now(datetime.timezone.utc).isoformat())
 try:
  r=requests.get(url,timeout=12);row.update(status=r.status_code,date=r.headers.get('Date'),final=r.url)
  if r.status_code in (403,429):raise SystemExit(r.status_code)
  r.raise_for_status()
  s=bs4.BeautifulSoup(r.content,'html.parser')
  for tr in s.select('tr'):
   t=[td.get_text(' ',strip=True) for td in tr.select('td')]
   if len(t)==2 and t[0] in ['Sales','Rating','Published','License','Blender Version']:row[t[0]]=t[1]
  row['oferta']=s.get_text(' ',strip=True).split('Seats:')[-1][-1600:].split('© 2026 Superhive')[0]
 except Exception as e:row['error']=str(e)
 (out/(url.split('/')[-1]+'.json')).write_text(json.dumps(row,ensure_ascii=False,indent=2),encoding='utf8')
 time.sleep(.65)
