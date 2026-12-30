"""Dos cortes públicos de H25. Sin argumentos solo usa las tablas locales."""
from collections import Counter
import csv
from datetime import date, datetime
from decimal import Decimal as D, ROUND_CEILING
from hashlib import sha256
from io import StringIO
import json
from pathlib import Path
import sys
import time
from urllib.request import urlopen


ROOT = Path(__file__).resolve().parent
REPD = "https://assets.publishing.service.gov.uk/media/6af42ff0a4004bdbe54e54a5/REPD_Publication_Q3_2026.csv"
REPD_SHA = "48e76c49f33a1090e78108d1ea9bfe689b35963ea3be1bb4f6516d038a5ff862"
FTS = "https://www.find-tender.service.gov.uk/api/1.0/ocdsReleasePackages?updatedFrom=2026-11-02T00:00:00Z&updatedTo=2026-11-03T00:00:00Z&limit=100"
OGL = "www.nationalarchives.gov.uk/doc/open-government-licence/version/3/"
CORTE = date(2026, 9, 30)
FORMATO = "%d/%m/%Y"


def tabla(nombre, campos, filas):
    # Se preserva solo la proyección mínima para que la prueba sea repetible.
    with (ROOT / nombre).open("w", encoding="utf-8", newline="") as f:
        out = csv.writer(f, delimiter=";", lineterminator="\n")
        out.writerow(campos.split())
        out.writerows(filas)


def leer(nombre):
    with (ROOT / nombre).open(encoding="utf-8-sig") as f:
        return list(csv.DictReader(f, delimiter=";"))


def descargar_repd():
    with urlopen(REPD, timeout=30) as r:
        datos = r.read()
        if sha256(datos).hexdigest() != REPD_SHA:
            raise ValueError("Ha cambiado la versión de REPD. Conservar el corte local.")
    rows = list(csv.DictReader(StringIO(datos.decode("cp1252", errors="replace"), newline="")))
    bat = [x for x in rows if x["Technology Type"] == "Battery"]
    assert len({x["Ref ID"] for x in bat}) == len(bat)
    print("REPD", len(rows), "filas,", len(set(x["Ref ID"] for x in rows)), "ID distintos.")
    return [(x["Ref ID"], x["Development Status (short)"], x["Installed Capacity (MWelec)"],
             x["Planning Permission Expired"], x["Record Last Updated (dd/mm/yyyy)"]) for x in bat]


def descargar_fts():
    # Todas las etapas. 'award' solo no garantiza captar los modelos de aviso recientes.
    url = FTS
    vistos = set()
    paquetes = []
    contratos = {}
    while url:
        if not url.startswith(FTS) or url in vistos or len(vistos) >= 20:
            raise ValueError("Revisar paginación. No usar una captura incompleta.")
        vistos.add(url)
        with urlopen(url, timeout=30) as r:
            d = json.load(r)
        if d["license"].split("://")[-1] != OGL:
            raise ValueError("Verificar licencia del paquete")
        paquetes.extend(d["releases"])
        url = d.get("links", {}).get("next")
        if url:
            time.sleep(1)
    assert len({(p["ocid"], p["id"]) for p in paquetes}) == len(paquetes)
    filtrados = [p for p in paquetes if p["date"][:10] == "2026-11-02" and "contract" in p["tag"]]
    n = 0
    for p in sorted(filtrados, key=lambda x: (x["date"], x["id"])):
        for c in p.get("contracts", []):
            if c.get("status") != "active":
                continue
            n += 1
            periodo = c.get("period", {})
            importe = c.get("value", {})
            contratos[p["ocid"], c["id"]] = (p["id"], c["id"], periodo.get("endDate", "")[:10],
                periodo.get("maxExtentDate", "")[:10], c.get("hasRenewal", ""),
                importe.get("amount", "") if importe.get("currency") == "GBP" else "", p["ocid"])
    print("FTS", len(vistos), "páginas,", len(paquetes), "avisos,", len(filtrados),
          "con contract,", n, "filas activas,", len(contratos), "claves.")
    return list(contratos.values())


def comprobar_cierres(filas):
    historias = []
    for aviso, contrato, fin, maximo, _, _, ocid in filas:
        if not fin or fin > "2026-11-30":
            continue
        url = FTS.split("?")[0] + "/" + ocid
        time.sleep(1)
        with urlopen(url, timeout=30) as r:
            d = json.load(r)
        assert d["license"].split("://")[-1] == OGL and not d.get("links", {}).get("next")
        muestra = [p for p in d["releases"] if p["date"][:10] <= "2026-12-29"]
        assert any(p["id"] == aviso for p in muestra)
        despues = [p for p in muestra if p["date"][:10] > "2026-11-02"]
        mismos = [(p, c) for p in despues for c in p.get("contracts", []) if c["id"] == contrato]
        historias.append((aviso, contrato, fin, maximo, len(despues), len(mismos),
                          ",".join(p["id"] for p, c in mismos),
                          ",".join(c.get("status", "ND") for p, c in mismos),
                          ",".join(c.get("period", {}).get("endDate", "ND")[:10] for p, c in mismos)))
    return historias


def baterias():
    todas = leer("BateriasREPD.csv")
    assert len({x["ref"] for x in todas}) == len(todas) == 2765
    espera = [x for x in todas if x["estado"] == "Awaiting Construction"]
    def zona(x):
        if not x["limite"]:
            return "ND"
        limite = datetime.strptime(x["limite"], FORMATO).date()
        if limite <= CORTE:
            return "hasta_sep26"
        return "12_meses" if limite <= date(2027, 9, 30) else "posterior"

    print("REPD baterías", len(todas), "sin MW", sum(not x["mw"].strip() for x in todas))
    print("En espera", len(espera), Counter(zona(x) for x in espera))
    for label in ["hasta_sep26", "ND", "12_meses", "posterior"]:
        filas = [x for x in espera if zona(x) == label]
        pot = [D(x["mw"]) for x in filas if x["mw"].strip()]
        viejas = sum(datetime.strptime(x["actualizacion"], FORMATO).date() < date(2025, 10, 1)
                     for x in filas if x["actualizacion"])
        print(label, "con MW", len(pot), "suma MW", sum(pot), ">=10 MW", sum(m >= 10 for m in pot),
              "actualizadas antes del 01-10-25", viejas)


def contratos():
    todos = leer("VencimientosFTS.csv")
    assert len({(x["aviso"], x["contrato"]) for x in todos}) == len(todos)
    assert len({(x["ocid"], x["contrato"]) for x in todos}) == len(todos)
    for grupo in [todos, [x for x in todos if x["gbp"] and D(x["gbp"]) >= 100000]]:
        base = [x for x in grupo if x["fin"]]
        opcion = [x for x in base if x["maximo"] > x["fin"]]
        proximos = [x for x in base if "2026-11-02" < x["fin"] <= "2027-11-02"]
        desplazados = [x for x in proximos if x["maximo"] > "2027-11-02"]
        print("FTS", len(grupo), "con fecha", len(base), "máxima posterior", len(opcion),
              "próximos 12 meses", len(proximos), "fuera si máxima", len(desplazados),
              "renovación explícita", sum(x["renovable"] == "True" for x in grupo))
    print("Avisos con contratos activos", len({x["aviso"] for x in todos}))
    historial = leer("ComprobacionCierresFTS.csv")
    assert {(x["aviso"], x["contrato"]) for x in historial} == {
        (x["aviso"], x["contrato"]) for x in todos if x["fin"] and x["fin"] <= "2026-11-30"}
    print("Cierres hasta noviembre", len(historial), "vencidos al publicarse",
          sum(x["fin"] <= "2026-11-02" for x in historial),
          "con otro aviso del mismo contrato", sum(int(x["mismos"]) > 0 for x in historial))


def umbrales():
    def n(importe, margen):
        return int((importe / margen).to_integral_value(rounding=ROUND_CEILING))
    salida = []
    for tarifa in [59, 119, 179]:
        for fijo in [D("30"), D("118.64")]:
            for descuento in (D(0), D(".20")):
                margen = D(tarifa) * (1 - descuento) * D(".97") * D(".90")
                a, b = [n(fijo + objetivo, margen) for objetivo in (100, 800)]
                salida.append([tarifa, fijo, descuento, margen, a, b, b + 1,
                               b*margen-fijo, (b-1)*margen-fijo, 2*b*margen])
    tabla("UmbralesProductosAWS.csv",
          "usd_mes fijo_eur descuento margen_eur n100 n800 n800_con_baja neto_n800 neto_una_baja pendiente_2meses",
          salida)


if __name__ == "__main__":
    if sys.argv[1:] == ["--obtener"]:
        repd = descargar_repd()
        fts = descargar_fts()
        cierres = comprobar_cierres(fts)
        tabla("BateriasREPD.csv", "ref estado mw limite actualizacion", repd)
        tabla("VencimientosFTS.csv", "aviso contrato fin maximo renovable gbp ocid", fts)
        tabla("ComprobacionCierresFTS.csv",
              "aviso contrato fin maximo posteriores mismos avisos_siguientes estados fechas_fin", cierres)
    elif sys.argv[1:]:
        raise SystemExit("Uso sin argumentos o --obtener para releer datos públicos")
    baterias()
    contratos()
    umbrales()
