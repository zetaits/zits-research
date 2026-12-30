"""Contraste H51. Solo lectura de datos locales, salidas en céntimos de euro."""
import csv
from itertools import combinations
from pathlib import Path

BASE = Path(__file__).resolve().parent


def read(name):
    with (BASE / name).open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def evaluate(lots, tariff, n302, inbound, reception, packing):
    prices = {}
    acquisition = {}
    for lot in lots:
        counts = {k: int(lot[k]) if "-" not in lot[k] else 0 for k in tariff}
        if lot["lote"] == "C":
            counts.update(hp302=n302, hp305=8-n302)
        assert sum(counts.values()) == int(lot["uds"])
        prices[lot["lote"]] = sum(counts[k] * tariff[k] for k in tariff)
        acquisition[lot["lote"]] = 100*int(lot["euros"]) + inbound + reception

    def bundle(ids):
        value = sum(prices[k] for k in ids)
        paid = max(0, value - (500 if value < 2000 else 0))
        outlay = sum(acquisition[k] for k in ids) + packing
        return ("+".join(ids), value, paid, outlay, paid-outlay)

    for k in prices:
        yield ("individual", *bundle([k]))
    yield ("todos", *bundle(prices))
    options = [bundle(ids) for n in range(1, len(lots)+1)
               for ids in combinations(prices, n)]
    assert len(options) == 1023
    yield ("mejor_no_vacio", *max(options, key=lambda a: (a[-1], -a[-2])))


def main():
    lots = read("LotesVacios.csv")
    assert len({r["url"] for r in lots}) == len(lots) == 10
    costs = {"solo_etiqueta": (0, 0, 0), "delegada": (265, 175, 125)}
    with (BASE / "MargenesVacios.csv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow("tarifa circuito hp302_en_C seleccion lotes valor cobro anticipo margen".split())
        for rate in ("ordinaria", "promocion"):
            tariff = {r["familia"]: int(r[rate+"_centimos"]) for r in read("TarifaVacios.csv")}
            for path, amounts in costs.items():
                for n302 in range(1, 8):
                    for row in evaluate(lots, tariff, n302, *amounts):
                        writer.writerow([rate, path, n302, *row])
                        if n302 in (1, 7) and row[0] != "individual":
                            print(rate, path, n302, *row)

    # Repetir el par C+F con máximos de tarifa ordinaria, sin costes de entrada.
    pair = [r for r in lots if r["lote"] in ("C", "F")]
    tariff = {r["familia"]: int(r["ordinaria_centimos"]) for r in read("TarifaVacios.csv")}
    _, _, _, paid, outlay, margin = next(
        r for r in evaluate(pair, tariff, 7, 0, 0, 0) if r[0] == "todos")
    fixed = 3000
    assert (paid, outlay, margin) == (2720, 1800, 920)
    # BTR solo para el subconjunto con 301 y 302. Atribuir color a los 9 dudosos.
    alternative = [r for r in lots if r["lote"] in ("D", "E", "F")]
    total = sum(int(r["uds"]) for r in alternative)
    black = 3 + 4 + 4
    revenue = black*234 + (total-black)*246
    base = sum(int(r["euros"]) * 100 for r in alternative)
    assert total == 22 and 110*revenue == 5808*100 and base == 5900
    print("BTR D+E+F coste", base, "pago favorable", revenue, "con 10 %", revenue*110//100)
    for goal in (10000, 80000):
        pairs = (goal + fixed + margin - 1) // margin
        print("meta", goal, "pares", pairs, "cartuchos", 13*pairs)
    for capital in (125000, 200000):
        max_pairs = (capital//10 - fixed)//outlay
        cash = capital - fixed - max_pairs*outlay
        print("banca", capital, "pares", max_pairs, "caja inicial tras compra", cash,
              "caja tras cobro", cash + paid*max_pairs, "neto con 3 ciclos", 3*margin*max_pairs-fixed)


if __name__ == "__main__":
    main()
