import requests, bs4, pathlib, json, datetime, zipfile
base='https://kdp.amazon.com/es_ES/help/topic/'
urls={k:base+k for k in 'G201834340 G201834330 G201648140 G8BKPU9AGVZSF9QF GK2MKZUL6U3SFBPZ GJD7DFFX6X88AK46 GPNK6AZSQH5JCL8G G202187760 G200672400 GGE5T76TWKA85DJM'.split()}
urls['contrato']='https://kdp.amazon.com/es_ES/terms-and-conditions'
with zipfile.ZipFile('KDPfuentes.zip','x',8) as z:
 for k,u in urls.items():
  try:
   r=requests.get(u,timeout=12)
   s=bs4.BeautifulSoup(r.content,'html.parser')
   print(k,r.status_code)
   if k=='contrato':
    pathlib.Path('ContratoKDP.txt').write_text('\n'.join(s.stripped_strings),encoding='utf8')
    continue
   z.writestr(k+'.txt','\n'.join(s.stripped_strings))
   z.writestr(k+'.json',json.dumps([datetime.datetime.now().astimezone().isoformat(),u,r.status_code,r.headers.get('Date')]))
  except Exception as e: print(e)
