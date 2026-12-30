"""H38. Sin red. Contraste de testimonios y caja sintética, nunca pedidos reales."""
import csv
from collections import Counter
from datetime import date, timedelta
from decimal import Decimal as D, ROUND_HALF_UP
from math import ceil
from pathlib import Path
from statistics import median, mean

ROOT = Path(__file__).parent
FX = D("0.90")
FIJO = D("30")


def filas(nombre):
    with (ROOT / nombre).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def cent(x):
    return x.quantize(D("0.01"), rounding=ROUND_HALF_UP)


def saldo(precio, iva_incluido=False):
    # Tarjeta internacional y supuesto de IVA del 20 % del ejemplo de la plataforma
    base = precio / D("1.20") if iva_incluido else precio
    comision = cent(base * D("1.20") * D("0.065") + D("0.50"))
    return cent(base) - comision


def resumen():
    ofertas = filas("OfertasBodas.csv")
    assert len({(o["titulo"], o["autor"]) for o in ofertas}) == len(ofertas) == 64
    precios = [D(o["precio_usd"]) for o in ofertas if D(o["precio_usd"])]
    print("Fichas, autores, de pago, mediana USD", len(ofertas),
          len({o["autor"] for o in ofertas}), len(precios), median(precios))
    print("Precios", sorted(Counter(precios).items()))
    datos = filas("SeriesFramer.csv")
    sanna = [D(t["valor"]) for t in datos if t["variable"] == "plantillas_con_IVA"]
    assert sum(sanna) == 1278 and len(sanna) == 7
    bruto = [x * FX for x in sanna]
    print("Bruto EUR con IVA, media, mediana, mínimo, máximo, sin mejor mes",
          cent(mean(bruto)), median(bruto), min(bruto), max(bruto),
          cent((sum(bruto) - max(bruto)) / 6))
    print("Meses >= 100, >= 800 y cero", sum(x >= 100 for x in bruto),
          sum(x >= 800 for x in bruto), bruto.count(0))
    ramish = sum(D(t["valor"]) for t in datos if t["variable"] == "mensual_no_conciliado")
    anuales = {t["variable"]: D(t["valor"]) for t in datos if t["periodo"] == "2025"}
    assert anuales["plantillas"] + anuales["afiliacion"] == anuales["total"]
    print("Ramish USD 2025 suma mensual, diferencia con licencias y con total",
          ramish, ramish - anuales["plantillas"], ramish - anuales["total"])
    for precio in (D(29), median(precios), D(99)):
        for incluido in (False, True):
            unitario = saldo(precio, incluido) * D("0.99") * FX
            print("Precio USD, IVA incluido, €/venta, n100, n800", precio, incluido,
                  unitario, ceil((100 + FIJO) / unitario), ceil((800 + FIJO) / unitario))
    return median(precios)


def simular(precio, n, banca):
    # Compras los días 4 y 18 de enero a junio. Cinco días de tránsito.
    giros = {}
    retenido = D(0)
    caja = D(banca)
    for mes in range(1, 7):
        caja -= FIJO
        cobros = D(0)
        for dia, ventas in [(4, (n + 1) // 2), (18, n // 2)]:
            retenido += saldo(precio) * ventas
            if retenido >= 50:
                envio = date(2027, mes, 28) if dia == 4 else date(2027, mes + 1, 14)
                abono = envio + timedelta(days=5)
                giros[abono] = cent((retenido - cent(retenido * D("0.01"))) * FX)
                retenido = D(0)
        for abono in list(giros):
            if abono.month == mes:
                cobros += giros.pop(abono)
        caja += cobros
        yield [banca, n, f"2027-{mes:02d}", FIJO, cobros, cobros - FIJO,
               caja, retenido, sum(giros.values())]


if __name__ == "__main__":
    precio = resumen()
    print("Ajuste hipotético por disputa USD antes de giro", saldo(precio) + D(15))
    with (ROOT / "CajaFramer.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["banca_eur", "ventas_mes", "mes_simulado", "fijo_eur",
                    "abonado_eur", "flujo_neto_eur", "caja_eur",
                    "bajo_minimo_usd", "en_curso_eur"])
        for banca in (1250, 2000):
            for ventas in (0, 1, 4, 20, 21):
                serie = list(simular(precio, ventas, banca))
                w.writerows(serie)
                print(banca, ventas, "flujo medio EUR", cent(mean(s[5] for s in serie)))
