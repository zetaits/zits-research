"""Evaluación posterior a la congelación del orden. Sin red, Python 3.10+."""
import argparse
from datetime import date
from pathlib import Path
from statistics import mean
from time import perf_counter

from zpa import DATA, group, index, publication, read, sort_case, write


def positions(rows, answers):
    hits = [r for r in rows if publication(r["publicacion"]) in answers]
    web = sorted((r for r in rows if r["web"]), key=lambda r: int(r["web"]))
    return dict(aptos=len(rows), web_aptos=len(web),
                web=next((i for i, r in enumerate(web, 1)
                          if publication(r["publicacion"]) in answers), ""),
                literal=min((int(r["literal"]) for r in hits), default=""),
                bm25=min((int(r["puesto"]) for r in hits), default=""))


def metrics(method, ranks):
    ranks = list(ranks)
    return dict(metodo=method, casos=len(ranks),
                **{f"en_{n}": sum(bool(r) and r <= n for r in ranks) for n in (1, 5, 10)},
                alguno=sum(bool(r) for r in ranks),
                mrr=round(mean(1/r if r else 0 for r in ranks), 6))


def diagnostic_pool(records, metadata):
    # Solo para diagnóstico. Se mezclan TODOS los casos y se añaden las respuestas.
    docs = {}
    for r in records + list(metadata.values()):
        if r["fecha"] and r["titulo"]:
            docs[(r["publicacion"], r["fecha"], r["titulo"])] = dict(
                via="externa", posicion=1, publicacion=r["publicacion"],
                fecha=r["fecha"], titulo=r["titulo"])
    return list(docs.values())


def evaluate(data, output):
    targets = index(read(data/"ObjetivosZPA.csv"), "caso")
    raw = read(data/"CandidatosZPA.csv")
    cases = group(raw, targets)
    frozen = group(read(output/"OrdenZPA.csv"), targets)
    # No se puntúa una lista recortada, de otro corpus o con el orden alterado.
    start = perf_counter()
    for key, t in targets.items():
        rows, _ = sort_case(t, cases[key])
        if [{k: str(v) for k, v in r.items()} for r in rows] != frozen[key]:
            raise ValueError(f"{key}: orden incoherente con la captura")
    print(f"Reclasificación de {len(targets)} casos y cotejo: {perf_counter()-start:.3f} s")
    answers = group(read(data/"RespuestasZPA.csv"), targets)
    meta = index(read(data/"MetadatosPremiosZPA.csv"), "referencia")
    pool = diagnostic_pool(raw, meta)
    result, dates = [], []
    for key, t in targets.items():
        ids = set(index(answers[key], "referencia"))
        if not ids:
            raise ValueError(f"{key}: falta el patrón de respuestas")
        initial = {publication(r["publicacion"]) for r in cases[key]}
        before = 0
        for ref in sorted(ids):
            r = meta[ref]
            status = "ND"
            if r["fecha"]:
                if publication(r["publicacion"]) != ref:
                    raise ValueError(ref)
                ok = date.fromisoformat(r["fecha"]) < date.fromisoformat(t["corte"])
                status = "anterior" if ok else "no anterior"
                before += ok
            dates.append(dict(caso=key, referencia=ref, corte=t["corte"], fecha=r["fecha"],
                              estado=status, presente=int(ref in initial)))
        enriched, _ = sort_case(t, cases[key]+pool)
        diag = positions(enriched, ids)
        result.append(dict(caso=key, referencias=len(ids), anteriores=before,
                           capturadas=len(ids & initial), **positions(frozen[key], ids),
                           diag_aptos=len(enriched), diag_literal=diag["literal"],
                           diag_bm25=diag["bm25"]))
    summary = [metrics(m, (r[m] for r in result))
               for m in ("web", "literal", "bm25", "diag_literal", "diag_bm25")]
    for name, rows in (("RevisionFechas", dates), ("Evaluacion", result), ("Metricas", summary)):
        write(output/(name+"ZPA.csv"), list(rows[0]), rows)
    print("Criterio para ampliar cumplido:",
          summary[2]["en_5"] >= 4 and summary[2]["en_5"]-summary[0]["en_5"] >= 2)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--datos", type=Path, default=DATA)
    parser.add_argument("--salida", type=Path, default=Path("resultado-zpa"))
    args = parser.parse_args()
    evaluate(args.datos, args.salida)
