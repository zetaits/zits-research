"""Python 3.10+ sin red. Euros, sin intereses sobre caja, sin capital externo."""
from pathlib import Path
import csv
from collections import Counter
from datetime import date, timedelta
from statistics import median
from decimal import Decimal as D

BASE = Path(__file__).parent
MONTHS = ["2025-12"] + [f"2026-{m:02}" for m in range(1,12)]
def read(name):
    with (BASE/name).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

def save(name, rows):
    with (BASE/name).open("w", encoding="utf-8", newline="") as f:
        csv.writer(f, lineterminator="\n").writerows(rows)

def when(r):
    return date.fromisoformat(r["data_publicacio_adjudicacio"][:10])

def value(r):
    return D(r["import_adjudicacio_sense"])

def describe(label, rows):
    by_month = Counter()
    vendors = Counter()
    days = []
    for r in rows:
        by_month[str(when(r))[:7]] += value(r)
        vendors[r["grupo"]] += value(r)
        days.append((when(r)-date.fromisoformat(r["termini_presentacio_ofertes"][:10])).days)
    assert "" not in vendors and min(days) >= 0
    print(label, len(rows), "oferta única", sum(r["ofertes_rebudes"]=="1" for r in rows),
          "ofertas mediana", median(int(r["ofertes_rebudes"]) for r in rows),
          "grupos",len(vendors), "mayor total",vendors.most_common(1),
          "total", sum(by_month.values()),"mediana",median(map(value,rows)),
          "meses con importe",len(by_month),"días mediana",median(days))
    return [by_month[m] for m in MONTHS]

def cycle(rows, budget, delay, haircut):
    # Repetición retrospectiva favorable. Coste del 80%, sin fijos.
    # No reinvertimos el margen. Se devuelve al fondo solo el coste financiado.
    pending = []
    cash = budget
    profit = Counter()
    worst = maximum = count = 0
    for r in rows:
        day = when(r)
        price = value(r)
        cost = (price*D("0.80")).quantize(D("0.01"))
        cash += sum(c for t,c in pending if t <= day)
        pending = [(t,c) for t,c in pending if t > day]
        if cost > cash or (budget-cash+cost)*haircut > budget/10:
            continue
        cash -= cost
        maximum = max(maximum,budget-cash)
        worst = max(worst,cost)
        paid = day+timedelta(days=delay)
        pending.append((paid,cost))
        profit[str(paid)[:7]] += price-cost
        count += 1
        assert cash+sum(c for _,c in pending) == budget
    series = [profit[m] for m in MONTHS]
    return [budget,delay,haircut,count,worst,maximum,
            sum(profit.values())-sum(series),*series]

if __name__ == "__main__":
    data = read("MuestraPSCP.csv")
    assert len(data)==len({(r["codi_organ"],r["codi_expedient"],r["numero_lot"]) for r in data})==222
    opened = sorted((r for r in data if r["procediment"].startswith("Obert")),
                    key=lambda r:(r["data_publicacio_adjudicacio"],r["id_intern"]))
    valid = [r for r in opened if 0 < value(r) <= D(r["pressupost_licitacio_sense"])]
    office = [r for r in valid if r["codi_cpv"].startswith("30")]
    assert len(opened)==60 and len(valid)==57
    save("VolumenLotes.csv",[["serie",*MONTHS]]+[[s,*describe(s,rs)] for s,rs in
         [("abiertos",opened),("coherentes",valid),("CPV30",office)]])
    table = [["banca","dias","fraccion_perdida","lotes","peor_coste","max_pendiente",
              "margen_posterior",*MONTHS]]
    for b in [1250,2000]:
        for d in [30,60,90]:
            for h in map(D,["0","0.20","1"]):
                table.append(cycle(valid,b,d,h))
    save("CajaLotes.csv",table)
    for r in table[1:]:
        if r[1]==60:
            x=r[7:]
            print(r[:7],"media,mediana,mín,ceros,>=800",round(sum(x)/12,2),
                  median(x),min(x),x.count(0),sum(v>=800 for v in x))
    # No se suman los mecanismos siguientes.
    for b in [1250,2000]:
        print("Inversa",b,b*.0923/12,"una vuelta al 4%",b/24)
    print("SRAD bruto EUR/kW/mes",53*2586/6000)
    rounds=read("RondasMB.csv")
    assert len({r["inicio"] for r in rounds})==25
    n=sum(int(r["preguntas"]) for r in rounds)
    pool=sum(int(r["bolsa_USD"]) for r in rounds)
    print(n,pool)
    for rate in [.10,.50,3]:
        print(rate, "coste EUR",round(n*rate*.90,2), "cuota bolsa para 100/800",
              [round((target*12/.90+n*rate)/pool*100,2) for target in [100,800]])
