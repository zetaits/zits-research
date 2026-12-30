import requests,bs4,time,csv,re,json
s=requests.Session()
s.headers.update({'User-Agent':'ZitsResearch-public-issue-analysis'})
with open('ConsultasMantenimiento.tsv','x',encoding='utf8') as log:
 def get(u,**kwargs):
  time.sleep(1)
  r=s.get(u,timeout=12,**kwargs)
  print(r.status_code,r.url,sep='\t',file=log,flush=True)
  return r
 for path in ('','bounties','docs/payments','claims/qcnzrqg3E8a3xY7B'):
  r=get('https://algora.io/'+path)
  print(bs4.BeautifulSoup(r.content,'html.parser').title.get_text(),file=log)
 for n,q in enumerate(['org:tscircuit is:issue label:"💰 Rewarded" created:2025-12-01..2026-11-30','repo:tscircuit/3d-viewer is:issue label:"💰 Rewarded"']):
  r=get('https://api.github.com/search/issues',params={'q':q,'per_page':100})
  j=r.json()
  print(j['total_count'],j['incomplete_results'],file=log)
  rows=[(x['html_url'],x['created_at'],x['closed_at'],x['title'],' '.join(y['name'] for y in x['labels'])) for x in j['items']]
  with open('EtiquetasMRG'+str(n)+'.csv','x',encoding='utf8',newline='') as f:csv.writer(f).writerows(rows)
 with open('PremiosUI.csv','x',encoding='utf8',newline='') as f:
  w=csv.writer(f);w.writerow(['url','codigo','postulaciones_en_tabla','premio_bot'])
  for url,*_ in rows:
   r=get(url)
   if r.status_code in (403,429):break
   t=bs4.BeautifulSoup(r.content,'html.parser')
   awards=re.findall(r'@[\w-]+ has been awarded \$[\d,.]+',' '.join(t.stripped_strings))
   w.writerow([url,r.status_code,len(set(x['href'] for x in t.select('a[href]') if 'algora.io/claims/' in x['href'])),'|'.join(awards)])
   f.flush()
