"""Combinar exportaciones bibliográficas autorizadas sin usar la red."""
import argparse
import csv
from datetime import date
from pathlib import Path

from zpa import FIELDS, ROUTES, index, publication, read, write


def convert(path, case, route, bridge=""):
    if route not in ROUTES or (route == "salto" and not bridge):
        raise ValueError("Vía desconocida o salto sin puente")
    if bridge:
        publication(bridge)
    with path.open(encoding="utf-8-sig", newline="") as stream:
        rows = csv.reader(stream)
        for i, row in enumerate(rows):
            fields = [v.lower().strip().replace("_", " ") for v in row]
            if {"id", "title", "publication date"}.issubset(fields):
                break
            if i >= 2:
                raise ValueError(f"{path}: se esperaba id, title, publication date")
        else:
            raise ValueError(f"{path}: no se encontró cabecera")
        for pos, row in enumerate(rows, 1):
            if not row:
                continue
            r = dict(zip(fields, row, strict=True))
            pub = r["id"].replace("-", "").strip().upper()
            publication(pub)
            dt = r["publication date"].strip()
            if dt:
                dt = date.fromisoformat(dt).isoformat()
            yield dict(caso=case, publicacion=pub, fecha=dt, titulo=r["title"].strip(),
                       via=route, posicion=pos, puente=bridge)


def combine(folder):
    targets = index(read(folder/"ObjetivosZPA.csv"), "caso")
    results = []
    seen = set()
    for r in read(folder/"EntradasZPA.csv"):
        key = r["caso"], r["via"], r.get("puente", "")
        if key in seen or key[0] not in targets:
            raise ValueError(f"Vía duplicada u objetivo desconocido: {key}")
        seen.add(key)
        results.extend(convert(folder/r["archivo"], *key))
    if not results:
        raise ValueError("No hay candidatos")
    dest = folder/"CandidatosZPA.csv"
    if dest.exists():
        raise FileExistsError(f"Se conserva la captura existente en {dest}")
    write(dest, FIELDS, results)
    print(len(results), "filas leídas")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--datos", type=Path, required=True)
    combine(parser.parse_args().datos)
