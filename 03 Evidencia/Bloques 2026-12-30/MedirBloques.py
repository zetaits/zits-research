"""Corte H55. Python 3.10+ estándar, sin red ni pujas. Euros."""
import csv
from decimal import Decimal as D
from math import ceil
from pathlib import Path
from statistics import median, quantiles

ROOT = Path(__file__).resolve().parent
# InPost España a domicilio en Alemania. Masa optimista sin embalaje.
DE = [(3, "14.42"), (5, "15.08"), (7, "29.12"), (10, "35.51"),
      (15, "43.54"), (20, "49.76"), (25, "55.55")]


def porte(kg):
    return next(D(precio) for limite, precio in DE if kg <= limite)


def medir(row):
    kg, precio = D(row["kg"]), D(row["eur"])
    assert kg >= 3 and precio > 0
    duplo = row["segmento"] == "duplo"
    remate = row["origen"] == "Catawiki"
    comision = D(3) + precio * D("0.09") if remate else D(0)
    coste = precio + comision
    venta = kg * (3 if duplo else 7)
    prima = kg * (3 if duplo else 9)
    # Sensibilidad. No se asigna esta tarifa a ninguna venta real.
    envio = porte(kg) if kg <= 25 else porte(kg / 2) * 2
    return dict(id=row["id"], origen=row["origen"], segmento=row["segmento"],
                coste_kg=round(coste / kg, 2), tarifa_compra=comision,
                coste_parcial=coste, es_base=venta-coste,
                es_prima_hipotetica=prima-coste,
                es_base_menos10=venta*D("0.9")-coste,
                es_prima_menos10=prima*D("0.9")-coste,
                porte_es_de=envio, de_4=kg*4-coste-envio,
                de_8=kg*8-coste-envio, de_13=kg*13-coste-envio)


def main():
    with (ROOT / "LotesPorPeso.csv").open(encoding="utf-8", newline="") as src:
        lotes = list(csv.DictReader(src))
    assert len({r["id"] for r in lotes}) == len(lotes) == 25
    assert all(r["id"] in r["url"] for r in lotes)
    datos = [medir(r) for r in lotes]
    for clave in ["es_base", "es_prima_hipotetica", "es_base_menos10",
                  "es_prima_menos10", "de_4", "de_8", "de_13"]:
        print(clave, [(r["id"], str(r[clave])) for r in datos if r[clave] > 0])
    for origen in ("Catawiki", "Wallapop"):
        for seg in ("mixto", "ruedas", "especial", "duplo"):
            m = [r["es_base"] for r in datos if r["origen"] == origen and r["segmento"] == seg]
            if m:
                print(origen, seg, len(m), min(m), median(m), max(m))
                if len(m) >= 10:
                    print("P10 a P90", quantiles(m, n=10, method="inclusive"))
    # Solo sensibilidad para el mejor remate. 5 € de subida y 10 € de gastos son supuestos.
    mejor = max(datos, key=lambda x: x["es_base"])
    assert mejor["id"] == "106285544" and mejor["es_base"] == D("14.22")
    for subida, gastos in [(0, 0), (0, 10), (5, 10)]:
        anticipo = mejor["coste_parcial"] + subida*D("1.09") + gastos
        margen = 63-anticipo
        print("anticipo y margen", anticipo, margen,
              "lotes 100/800", [ceil(D(t)/margen) for t in (100, 800)] if margen > 0 else "inviable",
              "lotes en riesgo total", [int(D(t)//anticipo) for t in (125, 200)])
    with (ROOT / "MargenPorPeso.csv").open("w", encoding="utf-8", newline="") as dst:
        writer = csv.DictWriter(dst, fieldnames=list(datos[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(datos)


if __name__ == "__main__":
    main()
