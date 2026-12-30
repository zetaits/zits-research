"""Cortes deterministas sobre adjudicaciones. No se estiman tasas de éxito."""
import csv
from decimal import Decimal as D, ROUND_CEILING
from pathlib import Path
from statistics import median

OUT = Path(__file__).resolve().parent
BASE = OUT.parent / "Disponibilidad 2026-12-30"
FX = D("0.90") * D("0.97")


def read(name):
    with (BASE / name).open(encoding="utf-8-sig", newline="") as src:
        return list(csv.DictReader(src))


def save(name, rows):
    with (OUT / name).open("w", encoding="utf-8", newline="") as dst:
        csv.writer(dst, lineterminator="\n").writerows(rows)


def ceil(x):
    return int(x.to_integral_value(rounding=ROUND_CEILING))


prizes = [r for r in read("PremiosPublicados.csv") if r["anuncio"] != "Gaea 715 repetido"]
pot = sum(int(r["fondo_usd"]) for r in prizes)
assert len(prizes) == 18 and pot == 51000
monthly = read("MesesPremios.csv")
months = [k for k in monthly[0] if k.startswith(("2025-", "2026-"))]
assert len(months) == 12 and len(monthly) == 20
assert sum(D(r["usd_total"]) for r in monthly).quantize(D("1")) == pot
rows = [["gasto_eur", "objetivo_eur", "usd_minimos_enteros", "porcentaje_fondo",
         "premios_1000", "premios_2000", "superan_media", "superan_mediana",
         "superan_media_sin_mejor_mes", "superan_todo", "sin_cobro_exceso_125", "sin_cobro_exceso_200"]]
for cost in map(D, ["0", "30", "118.64"]):
    for target in [100, 200, 300, 800]:
        need = (cost+target)*12/FX
        results = []
        for r in monthly:
            gross = [D(r[k])*FX for k in months]
            checks = (sum(gross)/12-cost >= target, median(gross)-cost >= target,
                      (sum(gross)-max(gross))/12-cost >= target)
            results.append([*checks, all(checks)])
        rows.append([cost, target, ceil(need), round(100*need/pot, 3),
                     ceil(need/1000), ceil(need/2000), *map(sum, zip(*results)),
                     *(int(D(limit)//cost)+1 if cost else "sin gasto" for limit in [125, 200])])
        print(*rows[-1])
save("UmbralesPatroll.csv", rows)
