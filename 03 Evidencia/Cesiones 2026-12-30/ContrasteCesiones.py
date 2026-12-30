"""Reproduce ResultadosCesiones.csv. Importes en euros, sin predecir liquidaciones."""
import csv
from decimal import Decimal as D, ROUND_CEILING, ROUND_HALF_UP
from pathlib import Path
from statistics import median

BASE = Path(__file__).resolve().parent


def leer(fichero):
    with (BASE / fichero).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def techo(x):
    return int(x.to_integral_value(rounding=ROUND_CEILING))


def dinero(x):
    return x.quantize(D("0.01"), rounding=ROUND_HALF_UP)


def contrastar():
    yield ["serie", "escenario", "medida", "valor"]
    mwh = D("207.05325")
    ofertas = []
    for fila in leer("OfertasCAE.csv"):
        p, total = D(fila["eur_mwh"]), D(fila["eur_lote"])
        coincide = dinero(p * mwh) == total
        yield ["CAE", fila["empresa"], "total_coherente", int(coincide)]
        if fila["admitida"] == "si":
            assert coincide and p >= 115
            ofertas.append(p)
        else:
            assert not coincide and p < 115
    yield ["CAE", "admitidas", "mediana_eur_mwh", median(ofertas)]
    precio = max(ofertas) + D("0.01")  # superar la mejor en un céntimo
    yield ["CAE", "contrafactual", "compra_eur", dinero(mwh * precio)]
    for aceptado in (D(1), D("0.95")):
        for meta in (100, 800):
            coste = mwh * precio + 30
            salida = (coste + meta) / (mwh * aceptado)
            yield ["CAE", f"aceptado_{aceptado}_meta_{meta}", "min_eur_mwh",
                   techo(salida * 100) / D(100)]
    for fila in leer("PreciosEPAL.csv"):
        fecha = fila["fecha"]
        compra = D(8)  # supuesto, no observada
        margen = D(fila["eur_palet_indice"]) - compra
        for banca in (1250, 2000):
            n = int(D(banca) / 10 / compra)
            yield ["EPAL", f"{fecha}_{banca}", "uds_expuestas", n]
            yield ["EPAL", f"{fecha}_{banca}", "media_eur_mes_6m", dinero(n*margen/6)]
        for meta in (100, 800):
            unidades = techo(meta / margen)
            yield ["EPAL", f"{fecha}_meta_{meta}", "uds_mes", unidades]
            yield ["EPAL", f"{fecha}_meta_{meta}", "capital_6_cohortes", unidades*compra*6]


if __name__ == "__main__":
    with (BASE / "ResultadosCesiones.csv").open("w", encoding="utf-8", newline="") as f:
        csv.writer(f, lineterminator="\n").writerows(contrastar())
