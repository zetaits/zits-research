"""Corte 30-12-2026. Solo biblioteca estándar, sin red. No suma canales."""
import csv
from decimal import Decimal as D, ROUND_HALF_UP
from math import ceil
from pathlib import Path
from statistics import median

ROOT = Path(__file__).resolve().parent
FX = D(".90")  # Sensibilidad EUR por USD, sin cotización observada.
KEEP = D(".97")
FIX = D(30)


def load(name):
    with (ROOT/name).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f, delimiter=";"))


def save(name, rows):
    with (ROOT/name).open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys(), delimiter=";", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def rnd(x, decimals=2):
    return D(x).quantize(D(1).scaleb(-decimals), rounding=ROUND_HALF_UP)


def jira():
    rows = load("Jira-20261230141440.csv")
    assert len({r["url"].split("/")[4] for r in rows}) == len(rows) == 16
    for label in ["Free app", "Try it free"]:
        group = [r for r in rows if r["modalidad"] == label]
        n = sorted(int(r["instalaciones"]) for r in group if r["instalaciones"])
        print(label, len(group), "ND", len(group)-len(n), n, "mediana", median(n),
              "cuota primeras dos", rnd(D(sum(n[-2:]))*100/sum(n)),
              "menos de 93", sum(x<93 for x in n))


def scenarios():
    result = []

    def add(hyp, var, unit, value):
        for fixed in [D(0), FIX]:
            counts = {f"para_{goal}":ceil((goal+fixed)/value) for goal in (100,800)}
            result.append(dict(id=hyp, caso=var, unidad=unit,
                               ingreso_unitario_eur=rnd(value,9), fijo_eur_mes=fixed, **counts))

    for share in [D("1"),D(".83")]:
        add("H24", f"10 USD al {share*100} por ciento", "sitios de 100 usuarios", 10*FX*share)
    for r in load("PreciosDatos.csv"):
        value = D(r["usd_por_contrato_1_mes"])*FX*KEEP
        add("H25", r["proveedor"], "contratos de un mes", value)
        for t in (100,800):
            assert ceil((t+FIX)/value)==int(r[f"licencias_para_{t}_supuesto"])
    for r in load("CortesJuegos.csv"):
        if r["anuncios_eur"] not in ("0","ND"):
            # No redondear el ingreso por mil partidas ni sumar ventanas.
            value = D(r["anuncios_eur"])/D(r["partidas"])
            add("H26",r["fecha_informe"],"partidas",value)
    add("H07","0.066 USD por punto","puntos exclusivos enteros",D(".066")*FX)
    for base in [D(6),D(10),D(15)]:
        add("H27",f"base repartible {base} EUR","ventas tras devoluciones",base*D(".37"))
    save("EscalaCanales.csv",result)


def cash():
    # Mismo precio de referencia aunque cambie la mezcla de contratos.
    # Anual equivalente a diez meses: escenario a partir de la web del proveedor.
    p = D(load("PreciosDatos.csv")[0]["usd_por_contrato_1_mes"])
    unit = p*FX*KEEP
    print("Precio mínimo USD para dos", ceil((800+FIX)/(2*FX*KEEP)*100)/100,
          "tipo mínimo EUR/USD", rnd((800+FIX)/(2*p*KEEP),6))
    for monthly, yearly in [(1,0),(2,0),(1,1),(0,2),(0,3)]:
        print("Mes, año y neto mensual equivalente",monthly,yearly,
              rnd((monthly*12+yearly*10)*unit/12-FIX))
    assert 2*unit-FIX == D("825.54")
    print("Dos contratos, precio un 3% menor",rnd(2*unit*D(".97")-FIX))
    print("Media mensual, tres clientes y 25% de descuento", rnd(3*unit*D(".75")-FIX))
    # Una mensualidad por organización. Si no se renueva un mes, no hay factura.
    variants = [("dos", [2]*12,0), ("una_renovacion_menos",[2]*5+[1]+[2]*6,0),
                ("dos_con_demora",[2]*12,2), ("sin_ventas",[0]*12,0)]
    rows = []
    for case, counts, delay in variants:
        for bank in [1250,2000]:
            net = []
            cashflow = []
            balance = D(bank)
            peak = balance
            worst = D(0)
            for i,n in enumerate(counts):
                earned = n*unit
                received = counts[i-delay]*unit if i>=delay else D(0)
                balance += received-FIX
                net.append(earned-FIX)
                cashflow.append(received-FIX)
                # Riesgo sobre patrimonio al cierre, solo devengos cobrables en este escenario.
                # No es una medición de la caída intrames o del riesgo de crédito.
                assets = bank+sum(net)
                peak = max(peak, assets)
                worst = max(worst,(peak-assets)/peak)
                rows.append(dict(caso=case,banca=bank,mes=i+1,contratos=n,
                                 neto_devengado=rnd(net[-1]),entrada_banco=rnd(received),
                                 caja_tras_fijos=rnd(balance),pendiente=rnd(assets-balance),
                                 caida_max_pct=rnd(worst*100)))
            print(case,bank,"media devengo y caja",rnd(sum(net)/12),rnd(sum(cashflow)/12),
                  "meses caja neta >=800",sum(x>=800 for x in cashflow),"caída %",rnd(100*worst))
    save("CajaDatos.csv",rows)
    for bank in (1250,2000):
        print("Banca",bank,"primer mes que excede 10% en vacío",int(D(bank)/10//FIX)+1)


def creators():
    r = load("Canjes3D.csv")
    assert sum(D(x["efectivo_usd"]) for x in r)==D("1756.58")
    assert sum(int(x["canjes_efectivo"]) for x in r)==16
    print("Tarjetas excluidas",sum(int(x["tarjetas_eur"]) for x in r))
    print("Efectivo 2025 medio EUR",rnd(D(r[2]["efectivo_usd"])*FX/12))
    print("Canje mínimo puntos enteros",ceil(100/D(".066")),
          "27,23 puntos si fueran exclusivos",rnd(D("27.23")*D(".066")*FX))
    for usd in (55,60):
        print("Lanzamientos/mes si meses posteriores a cero",usd,
              [ceil((t+FIX)/(usd*FX)) for t in (100,800)])


if __name__=="__main__":
    jira()
    scenarios()
    cash()
    creators()
