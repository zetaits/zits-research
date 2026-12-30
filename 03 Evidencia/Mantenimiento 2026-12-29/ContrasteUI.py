import requests,csv,bs4,time,re
def get(u):
 time.sleep(1)
 r=requests.get(u,timeout=12);r.raise_for_status()
 return bs4.BeautifulSoup(r.content,'html.parser')
with open('ContrasteUI.csv','x',encoding='utf8',newline='') as f:
 w=csv.writer(f);w.writerow(['issue','url','registro'])
 for i in [535,523,512,507]:
  t=get('https://github.com/tscircuit/3d-viewer/issues/'+str(i))
  for u in dict.fromkeys(x['href'] for x in t.select('a[href]') if 'algora.io/claims/' in x['href']):
   a=' '.join(get(u).stripped_strings)
   b=re.search(r'Total prize pool .*? Contributors',a)
   w.writerow([i,u,b[0] if b else 'ND']);f.flush()
