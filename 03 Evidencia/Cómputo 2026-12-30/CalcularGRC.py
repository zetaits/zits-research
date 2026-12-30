"""Cortes estáticos y escenarios H60. Python 3.10+, sin conexión ni dependencias."""
import csv
from pathlib import Path
from statistics import median

ROOT = Path(__file__).resolve().parent
PROJECT = 115000 / 14
RATE, FX, DAYS = 1.0305, 0.90, 30


def read(name):
    with (ROOT / name).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def write(name, rows):
    with (ROOT / name).open("w", encoding="utf-8", newline="") as f:
        csv.writer(f, lineterminator="\n").writerows(rows)


def available(name):
    data = read(name)
    assert len({r["servidor"] for r in data}) == len(data)
    free = [r for r in data if r["ocupado"] == "False"]
    priced = {r["servidor"]: (float(r["usd_dia_servidor"])/int(r["tarjetas"]),
                              int(r["tarjetas"]), int(r["mrl"]))
              for r in free if "USD-Blockchain" in r["monedas"] and float(r["usd_dia_servidor"]) > 0}
    print(name, "GPU exacta, libres, con precio USD, GPU libres con precio",
          len(data), len(free), len(priced), sum(v[1] for v in priced.values()))
    return priced


def mag(m, n, pressure):
    # m ya incorpora el primer equipo en el denominador.
    return PROJECT * n * m / (pressure * (PROJECT - m) + n * m)


def main():
    a = available("OfertaClore20261230180746.csv")
    b = available("OfertaClore20261230180816.csv")
    both = {k: v for k, v in a.items() if b.get(k) == v}
    cheap = min(v[0] for v in both.values())
    rents = sorted(v[0] for v in both.values() if v[1] == 1 and v[2] >= 720)
    print("Mismo id, precio, tarjetas y MRL", len(both), "mínimo diario", cheap)
    print("Una tarjeta y 720 horas", rents)
    costs = [(d * DAYS * 1.05 + 0.10) * FX for d in rents]
    prices = [float(r["usd_grc"]) for r in read("PreciosGRC.csv")]
    assert len(prices) == 86 and prices[0] == 0.00384
    print("USD/GRC mínimo, mediana, máximo", min(prices), median(prices), max(prices))
    ramp = [["proyecto", "equipo", "referencia", "equipos", "dia", "en_contrato",
             "fraccion_credito", "magnitud", "bruto_dia_eur", "bruto_acumulado_en_contrato_eur"]]
    rows = [["proyecto", "equipo", "presion", "magnitud_1", "usd_dia_equilibrio_sin_gastos",
             "bruto_1_eur", "coste_1_eur", "neto_1_sin_retirada_eur", "neto_1_MRC_eur",
             "umbral_precio_grc_sin_retirada_usd", "dias_equilibrio_sin_retirada"]]
    scaled = [["proyecto", "equipo", "precio_usd_grc", "presion", "oferta", "banca", "equipos",
               "coste_eur", "bruto_eur", "mejor_margen_antes_retirada_eur", "contratos_hasta_10pct"]]
    for seg in read("Magnitud3060.csv"):
        for level in ("q25", "mediana", "q75", "maximo"):
            m = float(seg[level])
            # Alternativas de denominador. No aplicar dos veces la dilución al dato marginal.
            for name, existing in (("aporte_ya_marginal", PROJECT - m),
                                   ("original_en_la_bolsa", PROJECT)):
                for count in (1, 2):
                    total = 0.0
                    for day_number in range(1, 61):
                        x = (1 - 2**(-min(day_number, DAYS)/7)) * 2**(-max(0, day_number-DAYS)/7)
                        value = PROJECT * count*m*x / (existing + count*m*x)
                        amount = value * RATE * prices[0] * FX
                        if day_number <= DAYS:
                            total += amount
                        if day_number in (1, 7, 14, 21, 30, 37, 44, 60):
                            ramp.append([seg["proyecto"], level, name, count, day_number,
                                         int(day_number <= DAYS), round(x, 6), round(value, 6),
                                         round(amount, 6), round(total, 4)])
            for pressure in (1, 2):
                first = mag(m, 1, pressure)
                day = RATE * first * prices[0]
                gross = day * DAYS * FX
                rows.append([seg["proyecto"], level, pressure, round(first, 4), round(day, 5),
                             round(gross, 2), round(costs[0], 2), round(gross-costs[0], 2),
                             round(gross*(1-5.6/DAYS)-costs[0], 2),
                             round(costs[0]/(DAYS*FX*RATE*first), 6), round(costs[0]/(day*FX), 2)])
                for price in (prices[0], median(prices), max(prices)):
                    for bank in (1250, 2000):
                        for source, cs in (("larga", costs), ("piso_ficticio", [cheap*DAYS*FX]*110)):
                            options = [(0, 0, 0, 0)]
                            for n in range(1, len(cs)+1):
                                c = sum(cs[:n])
                                if c > bank:
                                    break
                                rev = mag(m, n, pressure) * RATE * DAYS * price * FX
                                options.append((rev-c, n, c, rev))
                            net, n, cost, rev = max(options)
                            safe = max(k for _, k, c, _ in options if c <= bank*0.1)
                            scaled.append([seg["proyecto"], level, price, pressure, source, bank, n,
                                           round(cost, 2), round(rev, 2), round(net, 2), safe])
    write("RendimientosGRC.csv", rows)
    write("ArranqueGRC.csv", ramp)
    write("DilucionGRC.csv", scaled)
    for r in rows[1:]:
        if r[1] in ("maximo", "mediana") and r[2] == 1:
            print(*r)
    for r in scaled[1:]:
        if r[1] == "maximo" and r[5] == 2000 and r[0] == "Minecraft@Home":
            print(*r)


if __name__ == "__main__":
    main()
