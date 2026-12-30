import csv
from pathlib import Path
from collections import Counter
d=Path(__file__).parent
def read(name):
    with (d/name).open(encoding="utf-8-sig") as f:return list(csv.DictReader(f))
ahc=[r for r in read('SerieAHC.csv') if '2025-12'<=r['finJST'][:7]<='2026-11']
assert len(ahc)==18 and all(r['http']=='200' for r in ahc)
jp={58,60,61,64,68,69,70,72,74} # lectura manual de condiciones
counts=Counter()
for r in ahc:
    i=int(r['url'].split('ahc')[1][:3])
    assert bool(r['indicios']) == (i in jp or i==62)
    counts[r['finJST'][:7],'JP' if i in jp else 'tarjetas' if i==62 else 'sin_indicio']+=1
s,=[r for r in read('SantaPremios.csv') if '2025-12'<=r['cierreUTC'][:7]<='2026-11']
p=[int(v) for k,v in s.items() if k.endswith('USD')]
n=int(s['equipos'])
print('max equipos con premio (%)',100*len(p)/n,'min sin premio',n-len(p),'USD por equipo si reparto uniforme',sum(p)/n)
with (d/'CierresConcursos.csv').open('w',encoding='utf-8',newline='') as f:
    w=csv.writer(f)
    w.writerow(['mes','AHC_residencia_JP','AHC_tarjetas','AHC_sin_indicio','Santa_bolsa_USD_por_cierre'])
    for m in ['2025-12']+[f'2026-{i:02}' for i in range(1,12)]:
        w.writerow([m,*[counts[m,c] for c in ('JP','tarjetas','sin_indicio')],sum(p) if m==s['cierreUTC'][:7] else 0])
for b in (1250,2000):
    print(b,'estrés sin premio, tres gastos hipotéticos de 50 EUR',150/b*100,'%, cinco',250/b*100,'%')
