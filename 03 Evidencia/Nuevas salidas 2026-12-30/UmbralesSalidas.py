"""Cálculo sin red. No simula reservas, ocupación ni compraventas reales."""
import csv
from decimal import Decimal as D, ROUND_CEILING
from pathlib import Path

base = Path(__file__).parent
with (base / "CondicionesSalidas.csv").open(encoding="utf-8") as f:
    datos = {r["variable"]: D(r["valor"]) for r in csv.DictReader(f)}

toneladas = datos["stock"] / 1000
importe = datos["precio"] * datos["stock"]
compra = importe + max(importe * datos["gestion"] / 100, datos["minimo"])
saldo = 1 - datos["comision_empresa"] / 100
assert compra == 255 and saldo == D("0.70")


def minimo(x):
    return x.quantize(D("0.01"), rounding=ROUND_CEILING)


with (base / "ContrastesSalidas.csv").open("w", encoding="utf-8", newline="") as f:
    salida = csv.writer(f, lineterminator="\n")
    salida.writerow(["hipotesis", "prueba", "escenario", "valor", "unidad"])
    with (base / "PreciosRecuperacion.csv").open(encoding="utf-8") as precios:
        for r in csv.DictReader(precios):
            for extremo in ("minimo", "maximo"):
                margen = toneladas * D(r[extremo + "_medio_eur_t"]) - compra
                salida.writerow(["H45", "comparacion_con_indice", r["periodo"] + "_" + extremo,
                                 margen, "EUR por lote antes de portes"])
    for banca in (1250, 2000):
        for codigo, expuesto in (("H45", compra), ("H46", datos["compensacion"])):
            salida.writerow([codigo, "perdida_si_se_materializa", banca, expuesto * 100 / banca,
                             "porcentaje banca inicial"])
            salida.writerow([codigo, "cobertura_minima", banca, expuesto - D("0.10") * banca,
                             "EUR antes de otros riesgos"])
    for meta in (0, 100, 800):
        salida.writerow(["H45", "precio_venta_un_lote", meta, minimo((meta + compra) / toneladas),
                         "EUR/t sin portes ni fijos"])
    for meta in (100, 800):
        for parte in (D("1"), D("0.2"), D("0.1")):
            bruto = (meta + 30) / (parte * saldo)
            salida.writerow(["H46", "base_mensual_meta_" + str(meta), parte, minimo(bruto),
                             "EUR antes de comision para fraccion supuesta del remanente"])
