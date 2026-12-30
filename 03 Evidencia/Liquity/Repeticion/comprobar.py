from pathlib import Path
import csv, json, zipfile
base=Path(__file__).parent
def table(name):
    with (base/(name+'.csv')).open(encoding='utf-8-sig') as f:
        return list(csv.reader(f,delimiter=';'))[1:]
def money(x):return float(x.replace(',','.'))
events=table('Oportunidades')
ids=table('Posiciones')
assert len(events)==27 and len(ids)==31
with zipfile.ZipFile(base/'Estados.zip') as ar:
    def get(n):return json.loads(ar.read(n))
    for row in events:
        k=int(row[0])-1
        b=int(row[3])
        first=int(row[5])
        samples=get(row[-1]+'-nz.json')
        positions=[x for x in ids if x[1]==row[-1]]
        snapshot=get('all'+str(first)+'.json')[str(['WETH','wstETH','rETH'].index(row[2]))]
        hits={key:coll for key,debt,coll in snapshot['rows'] if debt and coll*snapshot['price']<debt*snapshot['mcr']}
        assert len(samples)==len(positions)==int(row[4])
        assert all(int(x[2]) in hits for x in positions)
        delays=[]
        for seq in samples:
            assert seq['0']==0
            d=next(i for i in range(1,len(seq)) if seq[str(i)]==0)-1
            delays.append(d)
        assert b-min(delays)==first
        q=sum(min(hits[int(x[2])]//200,2*10**18) for x in positions)
        if row[2]!='WETH':q=int(get('quote'+str(k))['result'],16)
        assert abs((q+len(positions)*37500000000000000)/1e18-money(row[9]))<1e-10
for scenario in table('Escenarios'):
    period,delay,percent=scenario[:3]
    delay=int(delay)
    subset=[r for r in events if period=='Ambos' or r[1].startswith(period)]
    eligible=[r for r in subset if int(r[6])>delay]
    amount=sum(max(0,money(r[9])*money(r[10])*(1-money(percent)/100)*0.995-money(r[10+delay])) for r in eligible)
    assert len(eligible)==int(scenario[4]) and abs(amount-money(scenario[7]))<1e-5
print('OK. 27 lotes, 31 posiciones y 18 escenarios comprobados.')
