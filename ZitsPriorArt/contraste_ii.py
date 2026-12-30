"""Cotejo aislado posterior. El cálculo de métricas archivadas solo usa la biblioteca estándar."""
from collections import defaultdict
from datetime import date
from pathlib import Path
import argparse

from buscar_ii import DATA
from evaluar import metrics
from indice import connect, source, bibliography
from zpa import group, index, read, write, publication

OLD = DATA.parent/'ZitsPriorArt 2026-12-30'
METHODS = ('control','asistida')


def mapping(root, data, out):
    """No transferir fechas. Una fila por número y por miembro de la misma solicitud."""
    db = connect(root)
    rows = []
    for path, objectives, labels in ((OLD,"ObjetivosZPA.csv","RespuestasZPA.csv"),
                                      (data,"CohorteII.csv","ClaveII.csv")):
        targets = index(read(path/objectives),"caso")
        for r in read(path/labels):
            rows.append((r["caso"], r["referencia"], targets[r["caso"]]["corte"]))
    db.execute("create temp table answers(caso varchar,ref varchar,corte date)")
    db.executemany("insert into answers values (?,?,?)",rows)
    db.execute("""create temp table wanted as
        select caso,ref,corte,ref as doc from answers union
        select caso,ref,corte,if(ref='US'||patent_id,'US'||pgpub_id,'US'||patent_id)
        from answers join """+source(root,'pg_granted_pgpubs_crosswalk')+""" c
          on ref in ('US'||patent_id,'US'||pgpub_id)
        where c.patent_id is not null and c.pgpub_id is not null""")
    ans = db.execute("""select distinct caso, ref, doc, corte, fecha,
               case when fecha is null then 'ND' when fecha::date < corte then 'anterior'
               else 'no anterior' end estado
        from wanted left join (select id,fecha from ("""+bibliography(root)+""")
             where id between 1 and 99999999999 and length(titulo)>0
             and try_cast(fecha as date) between date '1976-01-01' and date '2024-12-31') x
        on doc='US'||cast(id as varchar) order by caso,ref,doc,fecha""").fetchall()
    db.close()
    fields = 'caso referencia documento corte fecha estado'.split()
    write(out/'CoberturaII.csv',fields,(dict(zip(fields,r)) for r in ans))


def check_order(targets, rows):
    ranks = defaultdict(dict)
    for r in rows:
        c, m, doc = r["caso"], r["metodo"], r["referencia"]
        pos = int(r['puesto'])
        if (m not in METHODS or date.fromisoformat(r['fecha'])>=date.fromisoformat(targets[c]['corte'])
                or publication(doc)!=doc or doc in ranks[c,m] or not 1<=pos<=100
                or pos!=len(ranks[c,m])+1):
            raise ValueError(f"Orden o fecha incoherentes en {c}, {m}")
        ranks[c,m][doc] = pos
    return ranks


def validate_capture(targets, path):
    timings = read(path/"TiemposII.csv")
    expected = {(c,m) for c in targets for m in METHODS}
    if len(timings)!=len(expected) or {(r["caso"],r["metodo"]) for r in timings}!=expected:
        raise ValueError("Mediciones incompletas")
    if any(r["estado"]!="ok" or int(r["brutos"])!=400 for r in timings):
        raise ValueError("La captura congelada tiene consultas incompletas")
    orders = check_order(targets,read(path/"OrdenII.csv"))
    if set(orders)!=expected or any(len(v)!=100 for v in orders.values()):
        raise ValueError("Se esperan cien posiciones por brazo en la captura publicada")
    return orders


def compare(data, out):
    targets = index(read(data/'CohorteII.csv'),'caso')
    answers = group(read(data/'ClaveII.csv'),targets)
    order = validate_capture(targets,out)
    rows = read(out/'CoberturaII.csv')
    early = defaultdict(set)
    for r in rows:
        if r["estado"]=='anterior':
            early[r['caso']].add(r['documento'])
    for prefix in ('Z','P'):
        print(prefix,'casos con publicación anterior en archivo, exacta / misma solicitud',
              [len({r['caso'] for r in rows if r['caso'].startswith(prefix)
                    and r['estado']=='anterior' and (extended or r['referencia']==r['documento'])})
               for extended in (False,True)])
    result = []
    for c in targets:
        ids = {x["referencia"] for x in answers[c]}
        if not ids or ids!={r["referencia"] for r in rows if r["caso"]==c}:
            raise ValueError(f"Faltan datos: {c}")
        valid = {r["referencia"] for r in rows if r["caso"]==c
                 and r["estado"]=="anterior" and r["referencia"]==r["documento"]}
        record = dict(caso=c,referencias=len(ids-{'ND'}),exactas=len(valid),con_cruce=len(early[c]))
        for m in METHODS:
            lookup = order[c,m]
            record[m+'_n'] = len(lookup)
            for name, keys in [(m, ids), (m+'_cruce', early[c])]:
                record[name] = min((lookup[d] for d in lookup.keys() & keys),default='')
        result.append(record)
    summary = [metrics(m,(r[m] for r in result))
               for m in ('control','asistida','control_cruce','asistida_cruce')]
    for r in summary:
        r['en_100'] = r.pop('alguno')
    for f, table in [('EvaluacionII', result),('MetricasII', summary)]:
        write(out/(f+'.csv'),list(table[0]),table)
    print("Continuar:",len(targets)==20 and summary[1]['en_5']>=4
          and summary[1]['en_5']-summary[0]['en_5']>=2)


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--datos', type=Path, default=DATA)
    p.add_argument('--salida', type=Path, default=Path("resultado-ii"))
    p.add_argument('--corpus', type=Path, help='Regenerar fechas y vínculos desde los TSV')
    args = p.parse_args()
    args.salida.mkdir(exist_ok=True,parents=True)
    if args.corpus:
        mapping(args.corpus,args.datos,args.salida)
    else:
        for file in ("OrdenII.csv","CoberturaII.csv","TiemposII.csv"):
            src, dst = args.datos/file, args.salida/file
            if src.resolve()!=dst.resolve():
                dst.write_bytes(src.read_bytes())
    compare(args.datos,args.salida)
