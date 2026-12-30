"""Solo post hoc. Comprueba los números conocidos directamente en el índice archivado."""
from buscar_ii import BASE, BLOCK, families, group, index, parameters, publication, read, sqlite3, write


def diagnose(root, data, out):
    conn = sqlite3.connect((root/'titulos.sqlite').resolve().as_uri()+'?mode=ro', uri=True)
    targets = index(read(data/"CohorteII.csv"),"caso")
    citations = group(read(data/"CitasII.csv"),targets)
    exclusions = {c:{publication(t["objetivo"])} | {publication(r["citada"]) for r in citations[c]}
                  for c,t in targets.items()}
    terms = read(out/"TiemposII.csv")
    order = read(out/"OrdenII.csv")
    eligible = [r for r in read(out/"CoberturaII.csv") if r["caso"] in targets and r["estado"]=="anterior"]
    fam = families(root,{r["documento"] for r in eligible}.union(*exclusions.values()))
    uid = lambda x: fam.get(x,x)
    result = []
    for r in eligible:
        case, doc = r["caso"], r["documento"]
        key = int(r["fecha"].replace("-",""))*BASE+int(doc[2:])
        title, = conn.execute("select titulo from docs where rowid=?", (key,)).fetchone()
        veto = uid(doc) in {uid(x) for x in exclusions[case]} or bool(BLOCK.search(title))
        for t in terms:
            if t["caso"]!=case:
                continue
            method = t["metodo"]
            hit = conn.execute("select bm25(docs) from docs where docs match ? and rowid=?",
                               (t["consulta"],key)).fetchone()
            last = next(float(o["bm25"]) for o in order if o["caso"]==case
                        and o["metodo"]==method and o["puesto"]=="100")
            status = ("excluido" if veto else "sin términos" if not hit else
                      "peor que 100" if round(hit[0],8)>last else "revisar orden")
            result.append(dict(caso=case, referencia=r["referencia"], documento=doc,
                               metodo=method, estado=status, bm25=f"{hit[0]:.8f}" if hit else "",
                               umbral_100=last))
    conn.close()
    write(out/"DiagnosticoII.csv",list(result[0]),result)


if __name__=="__main__":
    args = parameters()
    diagnose(args.carpeta,args.datos,args.salida)
