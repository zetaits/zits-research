import requests,time,pathlib,json,sys,datetime as dt,gzip
s=requests.Session()
s.headers.update({'User-Agent':'ZitsResearch/1.0 (public catalog analysis)'})
dest=pathlib.Path(sys.argv[1])
dest.mkdir(exist_ok=False)
api='https://api.modrinth.com/'
r=s.get(api+'v3/payout/platform_revenue?start=2025-12-01T00:00:00Z&end=2026-11-30T23:59:59Z',timeout=15)
r.raise_for_status()
(dest/'RepartoMR.json').write_bytes(r.content)
for i in range(0,10000,100):
 p={'limit':100,'offset':i,'index':'downloads','facets':json.dumps([['project_type:mod'],['created_timestamp>=1793491200'],['created_timestamp<1796083200']])}
 r=s.get(api+'v2/search',params=p,timeout=20)
 with (dest/'RegistroMR.tsv').open('a',encoding='utf8') as f:print(dt.datetime.now(dt.timezone.utc).isoformat(),r.url,r.status_code,sep='\t',file=f)
 r.raise_for_status()
 (dest/('pag%04d.json.gz'%i)).write_bytes(gzip.compress(r.content))
 a=r.json()
 print(i,len(a['hits']),a['total_hits'],flush=True)
 if i+100>=a['total_hits'] or len(a['hits'])<100:break
 time.sleep(.35)
