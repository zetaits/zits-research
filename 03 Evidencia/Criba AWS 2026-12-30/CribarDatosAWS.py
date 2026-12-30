"""Reproduce el corte sin red. --obtener verifica los originales antes de usarlos."""
import argparse
import collections
import csv
from decimal import Decimal
import hashlib
import io
import math
from pathlib import Path
import urllib.request

BASE = Path(__file__).resolve().parent
URL = "https://data.api.trade.gov.uk/v1/datasets/uk-trade-quotas/versions/v1.0.{}/reports/quotas-including-current-volumes/data?download=&format=csv"
SHA = {929: "73d7d401c117368843f83db3386413ac06e8e656d4720bd660aa440929e20e51",
       930: "d5e657c153771d4517afd0f6a57e72fdc28ca205e1cd49c21631af9b09a67577",
       931: "255cb91af21bf97431c54acce403f507b5a84f8fcd20725d0d0e0c5fbdca8edb",
       932: "15e070fb536e429155d83f67b758f2663e816ddbc2ae2f19cd4d34619fcfb84b",
       933: "63bc1a341a517a41be39cc52bff23098ca9396b983270a90c80064bc543f9ed6"}
MUESTRA = BASE / "CohorteDBT.csv"
PASOS = BASE / "TransicionesDBT.csv"
# Department for Business and Trade, UK trade quotas.
# Contains public sector information licensed under the Open Government Licence v3.0.


def obtener():
    salida, pasos = [], []
    for version, sha in SHA.items():
        with urllib.request.urlopen(URL.format(version), timeout=30) as f:
            data = f.read()
        if hashlib.sha256(data).hexdigest() != sha:
            raise ValueError(f"Ha cambiado la fuente {version}")
        filas = list(csv.DictReader(io.StringIO(data.decode("utf-8-sig"))))
        print(version, len(filas), sha)
        for r in filas:
            q = {k.removeprefix("quota_definition__"): v for k, v in r.items()}
            if q["validity_start_date"] == "2026-07-01":
                fila = [version, q["sid"], q["quota__order_number"],
                        q["quota__headings"][:4], q["status"],
                        q["last_allocation_date"], q["balance"]]
                if version in (929, 933):
                    salida.append(fila)
                elif q["sid"] in ("33155", "33175"):
                    pasos.append(fila)
    for fichero, datos in ((MUESTRA, salida), (PASOS, pasos)):
        s = io.StringIO()
        w = csv.writer(s, delimiter=";", lineterminator="\n")
        w.writerow("version sid orden primera_partida estado ultima_asignacion saldo".split())
        w.writerows(datos)
        if fichero.exists():
            if s.getvalue() != fichero.read_text(encoding="utf-8"):
                raise ValueError("Diferencias con el extracto local")
        else:
            fichero.write_bytes(s.getvalue().encode("utf-8"))


def filas_csv(path):
    with path.open(encoding="utf-8-sig") as f:
        return list(csv.DictReader(f, delimiter=";"))


def analizar():
    ofertas = filas_csv(BASE / "EscaparateDaaS.csv")
    print("Fichas", len(ofertas), "URL distintas", len({o["url"] for o in ofertas}),
          "vendedores", len({o["vendedor"] for o in ofertas}))
    for k in ("modalidad", "meses_visibles", "resenas", "ventas_publicas", "abonos"):
        print(k, dict(collections.Counter(o[k] for o in ofertas)))
    a, b = periodos = [{}, {}]
    for r in filas_csv(MUESTRA):
        grupo = periodos[(929, 933).index(int(r["version"]))]
        if r["sid"] in grupo:
            raise ValueError("sid repetido")
        grupo[r["sid"]] = r
    print("Solo en primera", len(a.keys()-b.keys()), "solo en segunda", len(b.keys()-a.keys()))
    pares = [(r, b[k]) for k, r in a.items() if k in b]
    for nombre, sub in [("Todo", pares), ("72/73", [(x, y) for x, y in pares
                                              if x["primera_partida"][:2] in ("72", "73")])]:
        print(nombre, len(sub), "órdenes distintas", len({x["orden"] for x, y in sub}))
        print("Transiciones", dict(collections.Counter((x["estado"], y["estado"]) for x, y in sub)))
        print("Dirección del saldo", dict(collections.Counter(
            "ND" if "#NA" in (x["saldo"], y["saldo"]) else
            int(Decimal(y["saldo"]).compare(Decimal(x["saldo"]))) for x, y in sub)))
        for x, y in sub:
            if x["estado"] != y["estado"]:
                print(x["orden"], x["primera_partida"], x["estado"], y["estado"], y["ultima_asignacion"])
    for r in filas_csv(PASOS):
        print(r["version"], r["orden"], r["estado"], r["ultima_asignacion"], r["saldo"])
    print("USD, fijos EUR, margen unitario EUR, n100, n800, neto tras una baja, n800 al -20%")
    for p in (49, 99, 249):
        for fijos in (Decimal(30), Decimal("118.64")):
            m = Decimal("0.90") * Decimal("0.97") * p
            n = math.ceil((800 + fijos) / m)
            print(p, fijos, m, math.ceil((100 + fijos) / m), n, (n - 1)*m - fijos,
                  math.ceil((800 + fijos) / (m * Decimal("0.8"))))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--obtener", action="store_true")
    if parser.parse_args().obtener:
        obtener()
    analizar()
