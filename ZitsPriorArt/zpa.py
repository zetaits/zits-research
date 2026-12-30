"""ZitsPriorArt. Búsqueda bibliográfica local. Python >= 3.10, sin dependencias."""
import argparse
import csv
import math
import re
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path
from urllib.parse import quote_plus

DATA = Path(__file__).resolve().parents[1] / "03 Evidencia" / "ZitsPriorArt 2026-12-30"
STOP = set("a an and as at be by for from in into is it method of on or system the to using with apparatus thereof".split())
ROUTES = {"web", "alternativa", "similar", "citada", "salto", "externa"}
FIELDS = ["caso","publicacion","fecha","titulo","via","posicion","puente"]
RANK = ["caso","puesto","publicacion","fecha","titulo","puntos","literal","web",
        "vias","coincidencias","ausentes","url"]


def read(path):
    with Path(path).open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def write(path, fields, rows):
    with Path(path).open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def publication(value):
    """Ignora código de tipo. No infiere equivalencia entre miembros de una familia."""
    match = re.fullmatch(r"([A-Z]{2})(\d{5,13})(?:[A-Z]\d?)?", value.strip().upper())
    if not match:
        raise ValueError(f"Identificador no válido: {value!r}")
    return "".join(match.groups())


def tokens(text):
    return [word[:-1] if len(word)>3 and word.endswith("s") and not word.endswith("ss") else word
            for word in re.findall("[a-z0-9]+",text.lower()) if word not in STOP and len(word)>1]


def index(rows, name):
    result = {}
    for row in rows:
        key = row[name]
        if not key or key in result:
            raise ValueError(f"Clave vacía o repetida: {key}")
        result[key] = row
    return result


def group(items, targets):
    groups = {k: [] for k in targets}
    for item in items:
        groups[item["caso"]].append(item)
    return groups


def accepted(target, records):
    reasons = Counter()
    limit = date.fromisoformat(target["corte"])
    if limit > date.fromisoformat(target["publicacion"]):
        raise ValueError("Corte posterior a la publicación del objetivo")
    own = publication(target["objetivo"])
    grouped = defaultdict(list)
    for r in records:
        if r["via"] not in ROUTES or int(r["posicion"]) < 1:
            raise ValueError("Ruta o posición no válida")
        grouped[publication(r["publicacion"])].append(r)
    direct = {key for key,rs in grouped.items() if any(r["via"]=="citada" for r in rs)}
    eligible = {}
    for key,rs in grouped.items():
        # No trasladar la fecha de una versión de publicación a otra con igual número.
        dated = {(r["publicacion"],date.fromisoformat(r["fecha"])) for r in rs if r["fecha"]}
        for pub,dt in dated:
            if re.fullmatch(r"US20\d{9}A\d",pub) and str(dt.year)!=pub[2:6]:
                raise ValueError(f"Año de publicación incoherente: {pub} {dt}")
        if key == own:
            reasons["objetivo"] += 1
        elif not dated:
            reasons["sin_fecha"] += 1
        elif len(dated)>1:
            reasons["ambiguo"] += 1
        elif next(iter(dated))[1] >= limit:
            reasons["tardia"] += 1
        elif key in direct:
            reasons["citada"] += 1
        else:
            pub,dt = next(iter(dated))
            same = [r for r in rs if r["publicacion"]==pub and r["titulo"].strip()]
            if not same:
                reasons["sin_titulo"] += 1
                continue
            best = max(same, key=lambda x:len(x["titulo"]))
            rank = min((int(r["posicion"]) for r in same if r["via"]=="web"),default=None)
            eligible[key] = dict(publicacion=pub,fecha=dt.isoformat(),titulo=best["titulo"],
                                 web=rank or "",vias="+".join(sorted({r["via"] for r in same})))
    reasons["unicos"]=len(grouped)
    reasons["aptos"]=len(eligible)
    return eligible,reasons


def sort_case(target, records):
    """BM25 sobre títulos del caso. Las palabras de la reformulación pesan la mitad."""
    docs,stats=accepted(target,records)
    if not docs:
        return [],stats
    main=set(tokens(target["consulta"]))
    extra=set(tokens(target["alternativa"]))-main
    if not main:
        raise ValueError("Falta consulta")
    words={k:tokens(d["titulo"]) for k,d in docs.items()}
    freq=Counter(w for row in words.values() for w in set(row))
    avg=sum(map(len,words.values()))/len(words) or 1
    scores={}
    for key,d in docs.items():
        counts=Counter(words[key])
        overlap=main & counts.keys()
        scores[key]=len(overlap)
        length=1.2*(.25+.75*len(words[key])/avg)
        score=0.
        for term in sorted((main | extra) & counts.keys()):
            idf=math.log(1+(len(words)-freq[term]+.5)/(freq[term]+.5))
            score += (1 if term in main else .5)*idf*2.2*counts[term]/(counts[term]+length)
        d.update(caso=target["caso"],puntos=round(score,6),
                 coincidencias=" ".join(sorted(overlap)),
                 ausentes=" ".join(sorted(main-overlap)),
                 url="https://patents.google.com/patent/"+d["publicacion"]+"/en")
    for n,key in enumerate(sorted(scores,key=lambda k:(-scores[k],k)),1):
        docs[key]["literal"]=n
    result=[]
    for n,key in enumerate(sorted(docs,key=lambda k:(-docs[k]["puntos"],k)),1):
        result.append(dict(docs[key],puesto=n))
    return result,stats


def search(targets, records, output):
    groups=group(records,targets)
    results,summary=[],[]
    for key,t in targets.items():
        rows,counts=sort_case(t,groups[key])
        results.extend(rows)
        summary.append({"caso":key,**counts})
    output.mkdir(exist_ok=True,parents=True)
    write(output/"OrdenZPA.csv",RANK,results)
    fields="caso unicos objetivo sin_fecha ambiguo tardia citada sin_titulo aptos".split()
    write(output/"FiltrosZPA.csv",fields,({f:s.get(f,0) for f in fields} for s in summary))
    print(len(targets),"casos,",len(results),"candidatos tras los filtros")


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("accion",choices=["buscar","consultas","ver"])
    parser.add_argument("--datos",type=Path,default=DATA)
    parser.add_argument("--salida",type=Path,default=Path("resultado-zpa"))
    parser.add_argument("--caso")
    args=parser.parse_args()
    if args.accion=="ver":
        rows=read(args.salida/"OrdenZPA.csv")
        for r in rows:
            if (not args.caso or r["caso"]==args.caso) and int(r["puesto"])<=5:
                print(r["caso"],r["puesto"],r["fecha"],r["titulo"],r["url"],
                      "\n  Términos que faltan en el título:",r["ausentes"])
        return
    targets=index(read(args.datos/"ObjetivosZPA.csv"),"caso")
    if args.accion=="buscar":
        search(targets,read(args.datos/"CandidatosZPA.csv"),args.salida)
        return
    for case,t in targets.items():
        if args.caso and args.caso!=case:
            continue
        for field in ("consulta","alternativa"):
            print(case,field,"https://patents.google.com/?q="+quote_plus(t[field])+
                  "&before=publication:"+t["corte"].replace("-",""))


if __name__=="__main__":
    main()
