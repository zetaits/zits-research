"""Sensibilidad, sin red. No asigna situación profesional ni costes individuales."""
import csv
from decimal import Decimal as D, ROUND_CEILING, ROUND_HALF_UP
from pathlib import Path

BASE = Path(__file__).resolve().parent


def leer(nombre):
    with (BASE / nombre).open(encoding="utf-8-sig") as f:
        return list(csv.DictReader(f, delimiter=";"))


def euros(x):
    return x.quantize(D(".01"), rounding=ROUND_HALF_UP)


def techo(x):
    return int(x.to_integral_value(rounding=ROUND_CEILING))


tarifas = leer("TarifasPublicasDaaS.csv")
autores = leer("TestimoniosPlantillas.csv")
assert len(tarifas) == 7 and len({r["proveedor"] for r in tarifas}) == 3
assert len(autores) == 3 and len({r["autor"] for r in autores}) == 2
r = autores[-1]
assert sum(D(r[k]) for k in ("regalias_separadas", "bonus", "magic")) == D(r["importe_min_dolares"])
# Tipos de 2026 aplicados a la base mensual elegida solo para la prueba sin ventas.
cuota = euros(D("653.59") * D(".315"))
assert cuota == D("205.88")
with (BASE / "SensibilidadLicencias.csv").open("w", encoding="utf-8", newline="") as f:
    out = csv.writer(f, delimiter=";", lineterminator="\n")
    out.writerow(["origen", "eur_por_usd", "coste_mensual_eur", "producto", "plan",
                  "dos_contratos_eur", "contratos_100", "contratos_800",
                  "contratos_800_si_falla_uno", "usos_canva_100", "usos_canva_800"])
    for origen, fx in [("supuesto", D(".90")), ("BCE_20261229", 1 / D("1.0662"))]:
        for fijo in [D("30"), D("118.64")]:
            for t in tarifas:
                margen = D(t["usd_mes"]) * D(".97") * fx
                n = [techo((v + fijo) / margen) for v in (100, 800)]
                out.writerow([origen, round(fx, 8), fijo, t["proveedor"], t["plan"],
                              euros(2 * margen - fijo), *n, n[1] + 1, "ND", "ND"])
            # Segundo testimonio del corte previo, coeficiente ilustrativo sin bonos.
            usos = [techo((v + fijo) / (D(".028") * fx)) for v in (100, 800)]
            out.writerow([origen, round(fx, 8), fijo, "Canva", "Intrepid-Yoghurt-419",
                          "ND", "ND", "ND", "ND", *usos])

for banca in [1250, 2000]:
    for gasto in [D("30"), D("118.64"), D("30") + cuota]:
        print(banca, gasto, "Primer mes que excede 10% sin ventas:", int(D(banca) / 10 / gasto) + 1)
