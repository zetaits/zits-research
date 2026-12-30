import requests,time,pathlib,json,sys
p=pathlib.Path(__file__).parent
out=p/sys.argv[1]
out.mkdir(exist_ok=False)
for x in json.loads((p/'ComentariosUI.json').read_text(encoding='utf-8-sig')):
 n=x['url'].split('/')[-1]
 u='https://api.github.com/repos/Expensify/App/issues/'+n+'/events?per_page=100'
 r=requests.get(u,timeout=12)
 if not r.ok:print(r.status_code);break
 ev=[(e['created_at'],e['event'],e.get('label',{}).get('name','')) for e in r.json() if e['event'] in ['assigned','unassigned','labeled','unlabeled','closed','reopened']]
 print(n,len(ev),'next' in r.links,[t for t in ev if t[2]=='Help Wanted'],flush=True)
 (out/(n+'.json')).write_text(json.dumps({'url':u,'mas':'next' in r.links,'eventos':ev}),encoding='utf8')
 time.sleep(.4)
