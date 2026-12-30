"""Python 3 de biblioteca estándar. Solo lee las dos capturas archivadas."""
from pathlib import Path
from statistics import median
from decimal import Decimal as D
from math import ceil
import csv
import json

root = Path(__file__).parent

def read(name):
    return json.loads((root / name).read_text(encoding="utf-8-sig"), parse_float=D)

groups = read("SelecEspecialidades-20261230160114.json")
detail = read("CorteEspecialidades-20261230160159.json")
assert [x["id"] for g in groups for x in g["items"][:5]] == [x["id"] for x in detail]
for g in groups:
    counts = [x["users"] for x in g["items"]]
    assert counts == sorted(counts, reverse=True)
    print(g["query"], len(counts), "mediana", median(counts), "hasta dos", sum(x <= 2 for x in counts), "máximo", max(counts))

def get(owner):
    row, = [x for x in detail if x["listing"].split("/")[-2] == owner]
    return row

def rate(owner, code="apify-actor-start", tier="bronze"):
    e, = [a for a in get(owner)["events"] if a["code"] == code]
    return e["flat"] if e["flat"] is not None else e[tier]

fx, share = D("0.90"), D("0.8")
costs = {"bronze": (D(".20"), D(".20"), D(".000055")),
         "gold": (D(".13"), D(".18"), D(".000044"))}
out = []
def scenario(owner, plan, n, ram, sec, usd, variable, count):
    margin = (share * usd - variable) * fx
    assert margin > 0
    for fixed in (D(30), D("118.64")):
        out.append([owner, plan, n, ram, sec, usd, f"{variable:.8f}", f"{margin:.8f}", count, fixed,
                    f"{count*margin-fixed:.2f}", f"{count*margin/2-fixed:.2f}",
                    *[ceil((x+fixed)/margin) for x in (100,800)]])

for owner, events in [("moonweil", ["apify-default-dataset-item"]),
                      ("danitn11", ["background-removal", "apify-default-dataset-item"]),
                      ("examsens.ai", ["qr-code-generated"])]:
    ram = get(owner)["defaultMB"] // 1024
    price = ram*rate(owner) + sum(rate(owner, e) for e in events)
    total = get(owner)["runs30"]["TOTAL"]
    print(owner, price, price * total * share * fx)
    scenario(owner, "bronze sin costes variables", 1, ram, "", price, 0, total)

for fixed in (D(30), D("118.64")):
    count = get("cheapapi")["runs30"]["SUCCEEDED"]
    print("cheapapi fotos por lote sin costes variables", fixed,
          [ceil(((goal+fixed)/(count*share*fx) - 4*rate("cheapapi")) / rate("cheapapi", "screenshot")) for goal in (100,800)])

owner = "dz_omar"
for tier, (cpu, traffic, writes) in costs.items():
    for n, ram, sec in [(1,1,30), (10,2,300)]:
        price = (rate(owner, tier=tier)*ram + n*rate(owner,"screenshot-captured",tier)
                 + rate(owner,"actor-memory-gb-30seconds",tier)*ram*(sec//30))
        cost = cpu*ram*(sec-5)/3600 + n*(D(".002")*traffic + writes)
        scenario(owner, tier, n, ram, sec, price, cost, get(owner)["runs30"]["SUCCEEDED"])
        if ram == 2:
            scenario(owner, tier + " inicio unico", n, ram, sec, price-rate(owner, tier=tier),
                     cost, get(owner)["runs30"]["SUCCEEDED"])

with (root / "VolumenEspecialidades.csv").open("w", newline="", encoding="utf-8") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow("autor plan piezas GB segundos precio_USD variable_USD margen_EUR ejecuciones_base fijos_EUR neto100pct_EUR neto50pct_EUR elegibles100 elegibles800".split())
    w.writerows(out)
