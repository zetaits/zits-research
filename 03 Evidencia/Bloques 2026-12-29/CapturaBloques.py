import requests, bs4, pathlib, json, datetime, zipfile, concurrent.futures
urls=json.loads(pathlib.Path("BloquesConsultas.json").read_text('utf-8-sig'))['urls']
def fetch(pair):
 k,u=pair
 try:
  r=requests.get(u,timeout=12)
  t='\n'.join(bs4.BeautifulSoup(r.content,'html.parser').stripped_strings)
  return k,r.status_code,t,datetime.datetime.now().astimezone().isoformat()
 except Exception as e:return k,0,str(e),None
with zipfile.ZipFile('BloquesLecturas.zip','x',8) as z,concurrent.futures.ThreadPoolExecutor(2) as pool:
 for k,status,t,fecha in pool.map(fetch,urls.items()):
  print(k,status,len(t),t[:45])
  z.writestr(k+'.txt',t)
  z.writestr(k+'.json',json.dumps([urls[k],fecha,status]))

