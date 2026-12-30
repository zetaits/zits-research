import requests,bs4,time,csv,re
from pathlib import Path
with Path(__file__).with_name('SerieAHC.csv').open('x',encoding='utf-8',newline='') as f:
 w=csv.writer(f)
 w.writerow(['url','http','inicioJST','finJST','indicios'])
 for i in range(55,85):
  u=f'https://atcoder.jp/contests/ahc{i:03d}?lang=en'
  time.sleep(1)
  try:
   r=requests.get(u,timeout=10)
   s=bs4.BeautifulSoup(r.content,'html.parser').select_one('#main-container')
   t=' '.join(s.stripped_strings)
   dates=re.findall(r'20\d\d-\d\d-\d\d \d\d:\d\d:\d\d',t)
   kw=sorted(set(re.findall(r'prize|award|gift|jpy|yen|amazon|賞|ギフト|円|プレゼント|景品',t,re.I)))
   print(i,dates[:2],kw,flush=True)
   w.writerow([u,r.status_code,*(dates+['',''])[:2],' '.join(kw)])
   f.flush()
   if len(dates)>1 and dates[1]>='2026-12':break
   if r.status_code==429:break
  except Exception as e:w.writerow([u,str(e),'','',''])
