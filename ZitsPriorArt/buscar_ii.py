"""Comparación local con corpus común, sin acceso a las respuestas."""
import argparse
from datetime import date
from pathlib import Path
import re
import sqlite3
import time

from indice import BASE, connect
from zpa import STOP, group, index, publication, read, write

DATA = Path(__file__).resolve().parents[1]/"03 Evidencia"/"ZitsPriorArt II 2026-12-30"
OMIT = STOP | set("that of this which using within from through across and or by for such as".split())
BLOCK = re.compile(r"cryptog|cipher|decrypt|encrypt|key management|malware|cyber|exploit|hacking|password|vulnerability|security attack|authentication|phishing|intrusion|weapon|biometric|biolog|virus|surveill|surveil|pathogen|bacteri|genomic|military|missile|firearm|nuclear|blockchain|cryptocurr|diagnos|medical|access control|fingerprint|gene therap|tumor|"
                   r"\baes\b|wiretap|vaccine|intruder|key exchange|delivery of drug|immuno|polynucleotide", re.I)


def query(text):
    terms = sorted({w for w in re.findall("[a-z0-9]+", text.lower())
                    if len(w)>1 and w not in OMIT})
    if not terms:
        raise ValueError('Consulta vacía')
    return ' OR '.join(f'"{w}"' for w in terms)


def top(db, text, cutoff, deadline, limit=400):
    maxkey = int(date.fromisoformat(cutoff).strftime("%Y%m%d"))*BASE
    db.set_progress_handler(lambda: int(time.perf_counter() > deadline), 5000)
    try:
        # El identificador incluye la fecha real de publicación, no la prioridad.
        return db.execute("""select rowid, titulo, bm25(docs) as score from docs
                  where docs match ? and rowid < ? order by score, rowid limit ?""",
                          (query(text), maxkey, limit)).fetchall()
    finally:
        db.set_progress_handler(None, 0)


def families(root, requested):
    db = connect(root)
    db.execute("create temp table wanted(pub varchar)")
    db.executemany("insert into wanted values (?)", [(p,) for p in sorted(requested)])
    path = (root/'family-members/*.parquet').as_posix()
    rows = db.execute("""select pub, min(family_id) from read_parquet(?)
        join (select pub, pub||code as doc from wanted cross join
              (values ('A'),('B1'),('B2'),('A1'),('A9'),('B')) as types(code)) on publication_number=doc
        group by pub having count(distinct family_id)=1""", [path]).fetchall()
    db.close()
    return dict(rows)


def ref(key):
    return 'US'+str(key % BASE)


def select(rows, method, exclude, family):
    banned = {family.get(p, p) for p in exclude}
    used = set()
    for pos, (key, title, score) in enumerate(rows, 1):
        pub = ref(key)
        uid = family.get(pub, pub)
        if pub in exclude or uid in banned or BLOCK.search(title):
            continue
        if (uid if method=='asistida' else pub) in used:
            continue
        used.add(uid if method=='asistida' else pub)
        if len(used)>100:
            break
        dt = str(key//BASE)
        yield dict(puesto=len(used), origen=pos, referencia=pub,
                   fecha=f"{dt[:4]}-{dt[4:6]}-{dt[6:]}", familia=family.get(pub,""),
                   bm25=f"{score:.8f}", titulo=title if len(used)<=5 else "")


def run(root, data, out):
    out.mkdir(exist_ok=True, parents=True)
    conn = sqlite3.connect((root/'titulos.sqlite').resolve().as_uri()+'?mode=ro', uri=True)
    conn.execute("pragma temp_store=memory")
    conn.execute("pragma cache_size=-128000")
    targets = index(read(data/"CohorteII.csv"),"caso")
    terms = index(read(data/"DescriptoresII.csv"),"caso")
    citations = group(read(data/"CitasII.csv"),targets)
    saved, excluded, times, needed = {}, {}, [], set()
    for case, t in targets.items():
        excluded[case] = {publication(t["objetivo"])} | {publication(c["citada"]) for c in citations[case]}
        needed.update(excluded[case])
        deadline = time.perf_counter()+120
        arms = [("control", t["titulo"]), ("asistida",terms[case]["consulta"])]
        if len(excluded) % 2 == 0:
            arms.reverse()
        for method, text in arms:
            start = time.perf_counter()
            try:
                rows = top(conn,text,t["corte"],deadline)
                state = "ok"
            except sqlite3.OperationalError as e:
                if str(e) != "interrupted":
                    raise
                rows, state = [], "tiempo"
            elapsed = time.perf_counter()-start
            saved[case,method] = rows
            needed.update(ref(k) for k,_,_ in rows)
            times.append(dict(caso=case,metodo=method,consulta=query(text),estado=state,
                              segundos=round(elapsed,4),brutos=len(rows)))
        print(case, [r["segundos"] for r in times[-2:]],flush=True)
    conn.close()
    start = time.perf_counter()
    family = families(root,needed)
    final = [dict(caso=c, metodo=m, **row) for (c,m),rows in saved.items()
             for row in select(rows,m,excluded[c],family)]
    print("Agrupación",round(time.perf_counter()-start,3), "s", len(family), "de", len(needed))
    write(out/"OrdenII.csv","caso metodo puesto origen referencia fecha familia bm25 titulo".split(),final)
    write(out/"TiemposII.csv",list(times[0]),times)


def parameters():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("carpeta", type=Path)
    p.add_argument("--datos", type=Path, default=DATA)
    p.add_argument("--salida", type=Path, default=Path("resultado-ii"))
    return p.parse_args()


if __name__ == "__main__":
    args = parameters()
    run(args.carpeta,args.datos,args.salida)
