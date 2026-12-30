"""Ejecutar sin conexión, Python 3.9+. Corte retrospectivo de H50, 30-12-2026."""
from decimal import Decimal as D
from math import ceil
from pathlib import Path
import csv


def dinero(x):
    return f"{x:.2f}"


with Path(__file__).with_name("CuentasArgentona.csv").open(encoding="utf-8-sig") as f:
    lector = csv.reader(f, delimiter=";")
    next(lector)
    ingresos = costes = pagos = D(0)
    print("Argentona, saldos anuales recalculados y equivalencias /12, luego diferencias con saldos impresos")
    for year, *fila in lector:
        i, e, m, c, t, saldo, tc, sc = map(D, fila)
        assert e + m + c == t
        ingresos += i
        costes += t
        pagos += tc
        print(year, *map(dinero, (i-t, (i-t)/12, i-tc, (i-tc)/12, i-t-saldo, i-tc-sc)))
    print("Ingresos, costes totales, resultado total y resultado solo clientes",
          ingresos, costes, ingresos-costes, ingresos-pagos)
print("kWh por sesión, primer punto", dinero(D("57485.6")/5762))
print("Cáceres, saldo previsto por punto y año según importes con impuestos",
      dinero(D("15213.48")*D("0.45")-D("2022.99")-D("4861.80")))
for n in (29, 36):
    print("Cáceres, puntos, canon mensual y garantía sobre cinco años al mínimo",
          n, n*6, D(".05")*n*6*60)

canon = D("599")
garantia = D("270.16")
energia = D(".15")  # supuesto de coste variable de caja por kWh entregado
print("Estivella, escenarios en euros y kWh cobrados al mes. Caja desde un ejercicio posterior al inicial")
print("Gastos extra/mes, kWh municipales/año, margen/kWh, kWh para 100 y 800, uso nominal para 800, caja a 30 días para 100 y 800")
for otros, gratis in [(0, 0), (200, 1000)]:
    fijo = canon/12 + otros + gratis*energia/12
    for m in map(D, (".05", ".10", ".15")):
        k = [ceil((objetivo+fijo)/m) for objetivo in (100, 800)]
        # Pago de un año de canon junto con el primer ciclo modelado y depósito en metálico.
        caja = [garantia + canon + otros + energia*(v+D(gratis)/12) for v in k]
        print(otros, gratis, m, *k, dinero(D(100)*k[1]/(88*24*30))+"%", *map(dinero, caja))
    print("Resultado mes sin ventas", dinero(-fijo), "trimestre sin ventas", dinero(-3*fijo))
for banca in (1250, 2000):
    print("Banca", banca, "reserva tras garantía y canon anual", banca-garantia-canon,
          "caída por penalidad de 300 EUR", dinero(D(300)*100/banca)+"%")
