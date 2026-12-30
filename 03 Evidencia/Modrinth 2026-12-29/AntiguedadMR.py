import requests,time,json,gzip,pathlib,sys,datetime as dt
src=pathlib.Path(sys.argv[1])
ids=sorted(set(x['author_id'] for p in src.glob('pag*.json.gz') for x in json.load(gzip.open(p))['hits']))
s=requests.Session()
s.headers.update({'User-Agent':'ZitsResearch/1.0 (public catalog analysis)'})
with (src/'AntiguedadMR.tsv').open('x',encoding='utf8') as f:
 for i in range(0,len(ids),100):
  r=s.get('https://api.modrinth.com/v2/users',params={'ids':json.dumps(ids[i:i+100])},timeout=20)
  r.raise_for_status()
  for x in r.json():print(x['id'],x['created'][:10],dt.datetime.now(dt.timezone.utc).isoformat(),sep='\t',file=f)
  f.flush()
  time.sleep(.5)
