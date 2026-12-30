"""H23. Datos congelados. Python 3.10+ sin red, sin credenciales ni ejecuciones en Apify."""
import csv
import json
from collections import Counter
from decimal import Decimal as D, ROUND_HALF_UP
from math import ceil
from pathlib import Path
from statistics import mean, median

ROOT = Path(__file__).resolve().parent
FX = D("0.90")
FEE = D("0.80")
COSTS = [D("30"), D("118.64")]


def cent(x):
    return x.quantize(D("0.01"), rounding=ROUND_HALF_UP)


def load_json(filename):
    return json.loads((ROOT / filename).read_text(encoding="utf-8-sig"), parse_float=D)


def write(filename, rows):
    with (ROOT / filename).open("w", newline="", encoding="utf-8") as file:
        w = csv.DictWriter(file, fieldnames=rows[0], lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def audit():
    searches = load_json("BusquedasApify-20261230151808.json")
    results = [r for s in searches for r in s["items"]]
    print("Búsquedas, filas, ID únicos:", len(searches), len(results), len({r["id"] for r in results}))
    for s in searches:
        print(s["query"], len(s["items"]), Counter(r["users30"] for r in s["items"]).most_common(3))
    first = load_json("CorteProductosApify-20261230151700.json")
    data = first + load_json("ContramuestraApify-20261230151838.json") + load_json("FechaContableApify-20261230151953.json")
    actors = {a["name"]: a for a in data if "error" not in a}
    assert len(actors) == len({a["id"] for a in actors.values()}) == 21
    print("Consultados, obtenidos:", len(data), len(actors))
    for group in ("comercio", "transporte", "informes"):
        sample = [a for a in actors.values() if a["group"] == group]
        print(group, "usuarios por ficha", sorted(a["users30"] for a in sample),
              "ejecuciones", Counter((a["runs30"] or {}).get("TOTAL", "ND") for a in sample))
    return actors


def pilot():
    # Muestra antigua deliberadamente pequeña. Comparar por referencia como texto, no por posición.
    prior = ROOT.parent / "Decision 2026-12-30"
    with (prior / "PixelMuestra.csv").open(encoding="utf-8-sig") as file:
        products = list(csv.DictReader(file, delimiter=";"))
    with (prior / "Aft-20261230135439.csv").open(encoding="utf-8-sig") as file:
        cross = {r["ref"]: r for r in csv.DictReader(file, delimiter=";")}
    assert len(products) == 50 and len(cross) == 15
    codes = Counter(r["ean"] for r in products)
    issues = []
    joined = 0
    for p in products:
        code = p["ean"]
        key = p["referencia"]
        if not code:
            issues.append((key, "sin dato"))
        elif len(code) != 13 or not code.isascii() or not code.isdigit():
            issues.append((key, "formato"))
        elif (sum(int(x) * (3 if i % 2 else 1) for i, x in enumerate(code)) % 10):
            issues.append((key, "control"))
        elif code.startswith(("02", "04", "2", "05", "98", "99")) or codes[code] > 1:
            issues.append((key, "rango o repetición"))
        if key in cross:
            joined += 1
            if cross[key]["EAN"] != code:
                issues.append((key, "alternativa discrepante"))
    print("EAN revisados, contrastados, avisos:", len(products), joined, issues)
    assert joined == 15 and len(issues) == 2

    with (ROOT / "VersionesAppleApify.csv").open(encoding="utf-8") as file:
        versions = list(csv.DictReader(file))
    assert len({(v["cik"], v["cierre"]) for v in versions}) == 1
    for v in versions:
        assert cent(D(v["beneficio_millones_usd"]) * 1000 / D(v["acciones_diluidas_miles"])) == D(v["bpa_diluido_usd"])
    for cut, expected in (("2018-11-04", None), ("2018-11-05", "11.91"),
                          ("2019-12-31", "11.91"), ("2020-10-30", "2.98")):
        selected = max((v for v in versions if v["fecha_10k"] <= cut),
                       key=lambda v: v["fecha_10k"], default=None)
        result = selected["bpa_diluido_usd"] if selected else None
        assert result == expected
        print("Corte, BPA y documento", cut, result, selected and selected["tabla"])


def simulate(actors):
    # Hipótesis de ejecución, no consumos medidos: RAM de la ficha, segundos,
    # GB externos por ejecución y escritura de dataset por fila de resultado.
    cases = [
        ("catalogo", "muhzuhaib/google-shopping-feed-validator", "feed-monitored-day", 1, 60, "0.01", 1000),
        ("horarios", "afkdigital/gtfs-service-change-diff", "feed-pair-completed", 1, 90, "0.02", 100),
        ("informes", "helicto/sec-point-in-time-fundamentals", "result", 25, 30, "0.05", 25),
    ]
    limits, flows = [], []
    for product, key, event, batch, seconds, gb, writes in cases:
        actor = actors[key]
        usd = next(e["flat"] for e in actor["events"] if e["code"] == event)
        ram = D(actor["defaultMB"]) / 1024
        platform = ram * seconds / 3600 * D(".20") + D(gb) * D(".20") + writes * D(".005") / 1000
        # Solo el evento principal. Suponemos que las ejecuciones de cuentas gratuitas
        # no aportan ingresos ni generan costes a cargo del autor.
        for mult in (1, 3):
            cost = platform * mult
            margin = FX * (FEE * usd * batch - cost)
            if margin <= 0:
                raise ValueError(f"{product}: sin margen a este coste")
            for fixed in COSTS:
                small, target = (ceil((goal + fixed) / margin) for goal in (100, 800))
                limits.append(dict(producto=product, por_lote=batch, usd_evento=usd,
                                   multiplicador_coste=mult, coste_lote_usd=round(cost, 8),
                                   margen_lote_eur=round(margin, 8), fijo_eur=fixed,
                                   lotes_100=small, lotes_800=target,
                                   eventos_800=target * batch, total_si_mitad_elegible=target * 2))
                if mult != 1:
                    continue
                # Hipótesis de actividad constante sobre productos ya activos.
                # Sin altas iniciales, sin saldo pendiente previo. Mes M pagado en M+1.
                for bank in (1250, 2000):
                    for volume in (0, target):
                        pending = D(0)
                        cash = D(bank)
                        peak = D(bank)
                        worst = D(0)
                        monthly = []
                        for m in range(1, 7):
                            cash -= fixed
                            worst = max(worst, (peak - cash - pending) / peak)
                            payment = pending
                            cash += payment
                            pending = cent(volume * margin)
                            peak = max(peak, cash + pending)
                            monthly.append(payment - fixed)
                            flows.append(dict(producto=product, banca=bank, fijo_eur=fixed,
                                              lotes_mes=volume, mes=m, giro_eur=payment, neto_eur=monthly[-1],
                                              caja_eur=cash, saldo_en_curso_eur=pending,
                                              patrimonio_a_nominal_eur=cash + pending,
                                              caida_max_pct=cent(100 * worst)))
                        if bank == 1250 and volume:
                            print(product, fixed, "flujo medio, mediana, peor y meses >=800",
                                  cent(mean(monthly)), median(monthly), min(monthly), sum(x >= 800 for x in monthly))
    write("UmbralesProductosApify.csv", limits)
    write("CajaProductosApify.csv", flows)


if __name__ == "__main__":
    sample = audit()
    pilot()
    simulate(sample)
