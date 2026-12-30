"""Análisis sin red. Importes hipotéticos salvo las columnas transcritas de las fuentes."""
from collections import Counter, defaultdict
from decimal import Decimal as D
from pathlib import Path
from statistics import median, mean
import csv
import math

ROOT = Path(__file__).resolve().parent


def read(name):
    with (ROOT / (name+'.csv')).open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def write(name, columns, rows):
    with (ROOT / (name+'.csv')).open('w', encoding='utf-8', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(columns.split())
        w.writerows(rows)


def silver():
    all_months = read('RondasSilver')
    months = [m for m in all_months if m['participantes']]
    assert len(months)==11 and len(all_months)==12
    rates = [100*int(m["asignados"])/int(m["participantes"]) for m in months]
    participants, winners, amount = (sum(int(m[k]) for m in months)
                                     for k in ('participantes','asignados','nominal_eur'))
    print('Silver', participants,winners,amount,100*winners/participants,
          min(rates),median(rates),max(rates),amount/winners)
    print('Boletines por alias',Counter(r["darwin"] for r in read('AnunciosComisiones')))
    results = []
    for fee in (45,57):
        for size in (30000,90000,375000):
            for extra in (0,D('88.64')):
                cost = D(fee)+extra
                results.append([fee,size,extra,*[round((target+cost)*100/(D('.15')*size),4)
                                                 for target in (100,800)],3*cost,6*cost])
    write('UmbralesSilver','cuota_eur nominal_eur otros_eur pct_mes_100 pct_mes_800 tres_cuotas seis_cuotas', results)


def ranks(values):
    counts = Counter(values)
    rank = {}
    seen = 0
    for v in sorted(counts):
        rank[v] = seen+(counts[v]+1)/2
        seen += counts[v]
    return [rank[v] for v in values]


def spearman(rows):
    a,b = [ranks([float(r[k]) for r in rows]) for k in ('sharpe_is','sharpe_concurso')]
    ma, mb = mean(a),mean(b)
    return sum((x-ma)*(y-mb) for x,y in zip(a,b))/math.sqrt(
        sum((x-ma)**2 for x in a)*sum((y-mb)**2 for y in b))


def quant():
    rows = read('PosicionesQ23')
    assert [int(r['puesto']) for r in rows]==list(range(1,201))
    awarded = [r for r in rows if r['asignacion_usd_visible']]
    assert len({r['cuenta'] for r in awarded})==len(awarded)==7
    assert sum(int(r['asignacion_usd_visible']) for r in awarded)==2000000
    users = defaultdict(list)
    for r in rows:
        users[r['cuenta']].append(r)
    assert len(users)==32
    print('Q23 cuentas, Spearman filas',len(users),spearman(rows))
    print('Negativos concurso y OOS',*[sum(float(r[k])<0 for r in rows) for k in
                                      ('sharpe_concurso','sharpe_oos')])
    print('Filas de los adjudicatarios',sum(len(users[r['cuenta']]) for r in awarded))
    print('IS adjudicadas, todas',*[median(float(r['sharpe_is']) for r in g) for g in (awarded,rows)])
    for n in (7,20,50):
        cutoff = sorted((float(r['sharpe_is']) for r in rows),reverse=True)[n-1]
        keep = [r for r in rows if float(r['sharpe_is'])>=cutoff]
        print('Mejores IS con empates',n,cutoff,len(keep),len({r['cuenta'] for r in keep}),
              sum(bool(r['asignacion_usd_visible']) for r in keep))
    # Una elección por alias. En un empate se conservan los dos extremos posibles.
    maxima, chances = [], []
    for rs in users.values():
        best = max(float(r['sharpe_is']) for r in rs)
        selected = [r for r in rs if float(r['sharpe_is'])==best]
        hits = sum(bool(r['asignacion_usd_visible']) for r in selected)
        chances.append(sum(bool(r['asignacion_usd_visible']) for r in rs)/len(rs))
        maxima.append([rs[0]['cuenta'],len(rs),best,len(selected),int(hits==len(selected)),int(hits>0)])
    print('Conservar una fila por alias. Coincidencias min/max y esperadas al azar',
          sum(r[-2] for r in maxima),sum(r[-1] for r in maxima),sum(chances))
    write('SeleccionQ23','cuenta filas max_is empatadas min_coincidencias max_coincidencias',maxima)
    result = []
    for nominal in (1000000,500000,250000,100000,50000):
        for fixed in (0,30,D('118.64')):
            for months in (12,17):
                result.append([nominal,fixed,months,*[
                    round(100*(fixed+goal)*months/(D('.9')*D('.1')*nominal),4) for goal in (100,800)]])
    write('ExigenciaQ25','nominal_usd coste_eur_mes meses incremento_pct_100 incremento_pct_800',result)
    # Ejemplos ficticios de cierre tras normalización, sin modelar señales ni depósitos.
    high = D(1)
    pending = D(0)
    cash = []
    for i,(strategy,reference) in enumerate([('1.10','1.04'),('1.02','1.06'),('0.94','0.89'),
            ('1.05','1.04'),('1.15','1.06'),('1.18','1.21'),
            ('1.09','1.07'),('1.16','1.15'),('1.21','1.14'),
            ('1.23','1.14'),('1.25','1.12'),('1.20','1.08')],1):
        a,b = D(strategy),D(reference)
        score = a/max(b,1) if a>=1 else D(1)
        accrued = 100000*D('.1')*max(score-high,0)
        high = max(high,score)
        pending += accrued
        paid = pending if i%3==0 else D(0)
        cash.append([i,a,b,round(score,6),round(high,6),round(accrued,2),round(paid,2),
                     round(paid*D('.90')-30,2)])
        pending -= paid
    assert abs(sum(r[6] for r in cash)-10000*(high-1))<D('.02')
    write('EjemploMarcaQ25','mes estrategia referencia puntuacion marca generado_usd liquidado_usd neto_eur',cash)
    print('Caja 100k media/mediana/mínimo, meses >=800 y sin giro',mean(r[-1] for r in cash),
          median(r[-1] for r in cash),min(r[-1] for r in cash),sum(r[-1]>=800 for r in cash),
          sum(not r[6] for r in cash))


def balance():
    # Cinco meses de espera antes de la serie ficticia, suponiendo liquidación inmediata al cierre.
    example = read("EjemploMarcaQ25")
    payments = [D(0)]*5 + [D(r["liquidado_usd"])*D(".90") for r in example]
    rows = []
    for initial in (1250,2000):
        for fixed in (D(0),D(30),D("118.64")):
            cash = peak = D(initial)
            worst = D(0)
            first = recovery = short = None
            changes = []
            for month,pay in enumerate(payments,1):
                # Cada cuota se paga al inicio del mes. El ingreso llega después.
                cash -= fixed
                if cash < 0 and short is None:
                    short = month
                draw = (peak-cash)/peak
                worst = max(draw,worst)
                if draw>D(".10") and first is None:
                    first = month
                cash += pay
                peak = max(peak,cash)
                if recovery is None and cash>=initial and fixed>0:
                    recovery = month
                changes.append(pay-fixed)
            if short is not None:
                rows.append([initial,fixed,'ND','ND','ND','ND','ND','ND','ND','ND',first or '',recovery or '',short])
                continue
            rows.append([initial,fixed,round(cash,2),round(mean(changes),2),
                         round(median(changes),2),round(min(changes),2),
                         round(min(sum(changes[i:i+3]) for i in range(len(changes)-2)),2),
                         sum(not pay for pay in payments),sum(v>=800 for v in changes),
                         round(100*worst,2),first or '',recovery or '',''])
    write('CajaAmpliadaQ25','banca fijos saldo media mediana minimo peor_tres sin_giro meses800 caida_pct primer_exceso recupera_inicial primer_descubierto',rows)


def station():
    observations = read('PrecioEstacion')
    price = D(next(r['eur_geod'] for r in observations if r['fecha']=='2026-12-29'))
    cost = 695*D('.90')
    result = []
    for bank in (1250,2000):
        n = int(D(bank)//cost)
        for mult in (1,2,4,6):
            for per_day in (6,3):
                gross = price*per_day*30*mult
                result.append([bank,n,per_day,mult,cost,round(gross,2),round(gross*n,2),
                               round((gross*D('.98')-25-cost/24)*n,2),
                               round(100*(1-D(bank)*D('.1')/cost),2)])
    write('TechoEstaciones','banca_eur max_unidades geod_dia multiplicador compra_eur bruto_unidad bruto_conjunto neto_supuestos_conjunto rescate_pct_una',result)


if __name__=='__main__':
    silver()
    quant()
    balance()
    station()
