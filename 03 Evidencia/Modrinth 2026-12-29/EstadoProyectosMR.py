import requests,time,json,gzip,pathlib,sys,datetime as dt
src=pathlib.Path(sys.argv[1])
dest=src/'estados';dest.mkdir(exist_ok=False)
s=requests.Session()
s.headers.update({'User-Agent':'ZitsResearch/1.0 (public catalog analysis)'})
for p in sorted(src.glob('pag*.json.gz')):
 ids=[x['project_id'] for x in json.load(gzip.open(p))['hits']]
 r=s.get('https://api.modrinth.com/v2/projects',params={'ids':json.dumps(ids)},timeout=20)
 r.raise_for_status()
 rows=[{k:x.get(k) for k in ('id','published','updated','approved','status','monetization_status','organization','downloads','followers','versions')} for x in r.json()]
 (dest/(p.stem+'.txt')).write_text(json.dumps({'utc':dt.datetime.now(dt.timezone.utc).isoformat(),'source':r.url,'data':rows}),encoding='utf8')
 time.sleep(.5)
