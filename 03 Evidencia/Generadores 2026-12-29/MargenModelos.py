from pathlib import Path
import json,csv,math,os
from decimal import Decimal as D, ROUND_HALF_UP
os.chdir(Path(__file__).parent)
def money(x):return x.quantize(D('0.01'),rounding=ROUND_HALF_UP)
with open('EscalaModelos.csv','w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow('precio_USD venta_referida devoluciones_esperadas fijo_EUR regalia_USD esperado_EUR n100 n800'.split())
 for p in map(D,['2.70','5','6','17.40','25','29']):
  fee=money(p*D('.055'))+D('.49')
  royalty=money((p-fee)*D('.70'))
  for affiliate,refund,fixed in [(0,0,0),(5,10,30)]:
   r=royalty-money(royalty*affiliate/100)
   eur=r*D('.90')*D('.97')*(100-refund)/100
   w.writerow([p,affiliate,refund,fixed,r,eur,*[math.ceil((g+fixed)/eur) for g in (100,800)]])
with open('PanelModelos.csv','w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow(['url','sales','published','estado'])
 for url in sorted({x[1] for x in csv.reader(open('IndiceModelos.tsv',encoding='utf-8-sig'),delimiter='\t')}):
  p=Path('Corte0')/(url.split('/')[-1]+'.json')
  if p.exists():
   x=json.loads(p.read_text(encoding='utf8'));w.writerow([url,x.get('Sales'),x.get('Published'),x['final']])
  elif url.endswith('/real-city-generator'):w.writerow([url,'400+','about 1 month ago','lectura separada'])
  else:w.writerow([url,'','','ND'])
