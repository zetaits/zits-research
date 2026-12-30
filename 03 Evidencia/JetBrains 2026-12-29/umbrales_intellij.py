from pathlib import Path
import math, json, csv, datetime
from decimal import Decimal as D
root=Path(__file__).resolve().parent
def read(n):
    return json.loads((root/n).read_text(encoding="utf-8"))
def save(n,obj):
    (root/n).write_text(json.dumps(obj,indent=2,ensure_ascii=False),encoding="utf-8")
def keep(o,names):
    return {k:o[k] for k in names.split() if k in o}
for i in [12895,31709]:
    name=f'_api_plugins_{i}'
    p=read(name+'.json')
    a=keep(p,'id name downloads pricingModel purchaseInfo link')
    a['vendor']=keep(p['vendor'],'countryCode country isVerified isTrader')

    b=[keep(r,'id version cdate downloads channel listed hidden link') for r in read(name+'_updates.json')]

    dates=[datetime.datetime.fromtimestamp(int(r['cdate'])/1000,datetime.timezone.utc).date().isoformat() for r in b]
    print(a,len(b),[d for d in dates if d.startswith('2026')],math.log10(1+5*a['downloads']))
with (root/'UmbralesIntelliJ.csv').open('w',encoding='utf-8',newline='') as f:
    w=csv.writer(f)
    w.writerow(['EUR_banca','EUR_precio','comision','EUR_fijos','EUR_unitario','licencias_para_100','licencias_para_800','licencias_para_umbral_banco','EUR_3_meses_sin_ventas','supera_perdida_10pct'])
    for banca in (1250,2000):
        for price in (3,5,10):
            for fee in (D('0.15'),D('0.25')):
                unit=price*(1-fee)
                for fixed in (0,50):
                    w.writerow([banca,price,fee,fixed,unit,math.ceil((fixed+100)/unit),math.ceil((fixed+800)/unit),int(200//unit)+1,3*fixed,30*fixed>banca])

