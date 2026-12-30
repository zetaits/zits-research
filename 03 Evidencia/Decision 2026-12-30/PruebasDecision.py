"""Corte 30-12-2026. Python 3.10+, sin red. Regenera solo los CSV de cálculo."""
import csv
import json
from decimal import Decimal as D
from math import ceil, floor
from pathlib import Path
from statistics import median

base = Path(__file__).resolve().parent


def read(name):
    with (base / name).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f, delimiter=";"))


def write(name, rows):
    with (base / name).open("w", encoding="utf-8", newline="") as f:
        out = csv.DictWriter(f, fieldnames=rows[0].keys(), delimiter=";", lineterminator="\n")
        out.writeheader()
        out.writerows(rows)


def ean_ok(s):
    return len(s) == 13 and s.isdigit() and sum(int(c) * (1 if i%2 == 0 else 3)
                                                   for i,c in enumerate(s)) % 10 == 0


def euros(x):
    return x.quantize(D(".01"))


def up(x):
    return D(ceil(100*x))/100


def comercio():
    cat = read("PixelMuestra.csv")
    assert len({r["referencia"] for r in cat}) == len(cat) == 50
    good = [r for r in cat if ean_ok(r["ean"])]
    light = [r for r in good if int(r["stock"])>=10 and D(r["peso_kg"].replace(",", ".")) <= D(".2")]
    print("Catálogo, EAN válidos, ligeros con stock:",len(cat),len(good),len(light))
    print("Revisar EAN", [r["referencia"] for r in cat if r not in good])
    sizes = {r["ref"]:r for r in read("Aft-20261230135439.csv")}
    assert set(sizes) == {r["referencia"] for r in light}
    fit = {}
    for r in light:
        ref = r["referencia"]
        a = sizes[ref]
        assert a["EAN"] == r["ean"] and not a["error"]
        assert D(a["Peso"].split()[0]) == D(r["peso_kg"].replace(",", "."))*1000
        dims = [a[k] for k in ("Alto","Ancho","Largo")]
        if not all(dims):
            fit[ref] = "ND"
            continue
        assert all(x.endswith(" cm") for x in dims)
        sides = sorted(D(x.split()[0].replace(",", ".")) for x in dims)
        fit[ref] = "posible" if all(x<=lim for x,lim in zip(sides,(D("2.5"),23,33))) else "fuera"
    print("Antes de embalaje",fit)
    ratio = 1/D("1.21") - D(".15")
    for offer in read("OfertasH01.csv"):
        row = next(r for r in good if r["ean"] == offer["ean"])
        price = D(offer["oferta_iva_inc"]) + D(offer["porte_sup_peninsula"])
        assert D(row["preco_sem_iva_eur"].replace(",", ".")) == D(offer["coste_sin_iva"])
        print(row["referencia"],price, euros(price*ratio - D(offer["coste_sin_iva"]) - D("1.20")))
    out = []
    for r in light:
        buy = D(r["preco_sem_iva_eur"].replace(",", "."))
        for bank in (1250, 2000):
            for fixed, extra in [(69,D(0)),(39,D(0)),(0,D(".99"))]:
                risk = D(bank)/10 - 2*fixed
                # Sin valor de rescate. Fijos de dos meses al fallar, 45 días de caja.
                # 0,74 de eliminación y 0,18 de almacén son hipótesis, no un presupuesto.
                loss_unit = buy + D("1.20") + D(".74") + D(".18")
                n = max(0, min(int(r["stock"]), floor(risk/loss_unit)))
                assert n <= 100
                # Régimen repetido. Una cohorte completa cada 45 días, sin solapes.
                costs = buy + D("1.20") + D("3.26")*D("1.02") + D(".18") + D(".60") + extra
                out.append(dict(ref=r["referencia"],sobre_previo=fit[r["referencia"]],banca=bank,fijo_mes=fixed,extra_venta=extra,
                                stock=int(r["stock"]),uds_max=n,riesgo_eur=euros(2*fixed+n*loss_unit),
                                **{f"pvp_para_{t}":up((D("1.5")*(t+fixed)/n + costs)/ratio)
                                   if n else "ND" for t in (100,800)}))
    write("UmbralesLote.csv",out)
    for bank in (1250,2000):
        for fixed in (69,39,0):
            group = [r for r in out if r["banca"]==bank and r["fijo_mes"]==fixed and r["uds_max"] and r["sobre_previo"]=="posible"]
            print(bank,fixed,len(group),min(group,key=lambda r:r["pvp_para_100"],default=None))
    for buy,sale in ((9,25),(8,27)):
        # Escala para el objetivo con el tramo de preparación que corresponda.
        for t in (100,800):
            for n in range(1,501):
                prep = D("1.20") if n<=100 else D("1")
                margin = sale*ratio - buy - prep - D("3.26")*D("1.02") - D(".78")
                if n*margin >= D("1.5")*(t+69):
                    print("Hipótesis PVP, objetivo, uds, margen, adelanto sin IVA, rescate mínimo neto a 2000",
                          sale,t,n,euros(margin),n*(buy+prep)+138,up(100*(1-D(62)/(n*(buy+prep)))))
                    break
            else:
                print(sale,t,"supera 500")


def actores():
    data = json.loads((base/"MuestraActores.json").read_text(encoding="utf-8-sig"))
    all_rows = [x for q in data for x in q["items"]]
    print("Consultas, posiciones, ID únicos:",len(data),len(all_rows),len({x["id"] for x in all_rows}))
    group = [x for x in data[0]["items"] if x["url"].endswith("/pdf-text-extractor")]
    assert data[0]["query"] == "pdf to markdown" and len(group)==4
    for x in group:
        print(x["url"],x["stats"]["totalUsers30Days"],x["stats"]["totalRuns"])
    print("Mediana usuarios",median(x["stats"]["totalUsers30Days"] for x in group))
    rows = []
    for docs in (1,10,100,1000):
        for price in (D(".003"),D(".0024")):
            for cost in (D(0),D(".001")):
                unit = D(".90")*(D(".8")*(D(".005")+docs*price)-docs*cost)
                rows.append(dict(docs_run=docs,usd_doc=price,coste_usd_doc=cost,eur_run=unit,
                                 **{f"runs_{t}":ceil(D(t)/unit) for t in (100,800)}))
    write("VolumenActores.csv",rows)
    for x in rows:
        if x["usd_doc"]==D(".003") and x["coste_usd_doc"]==0:
            print(x)
    for bank in (1250,2000):
        n = bank//100
        assert n*12 > bank/10
        print("Óptica",bank,n,ceil(80/n),-12*n)


if __name__=="__main__":
    comercio()
    actores()
