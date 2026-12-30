"""Recalcula listas públicas. Python 3.10+ y duckdb 1.4.4. Sin red."""
from pathlib import Path
import csv
import hashlib
import sys
import duckdb

OUT = Path(__file__).resolve().parent
SRC = Path(sys.argv[1]).resolve()
runs = {
    "bm25.test": (.326, .584),
    "anticipate-0.6b.test": (.538, .796),
    "anticipate-0.6b-passages-cpc-bm25.test": (.562, .821),
    "anticipate-0.6b.all-us.test": (.174, .430),
}
files = ["queries", "qrels", *runs]
manifest = []
for name in files:
    path = SRC / (name + ".parquet")
    manifest.append([path.name, path.stat().st_size, hashlib.sha256(path.read_bytes()).hexdigest()])


def save(file, rows):
    with (OUT / file).open("w", encoding="utf-8", newline="") as out:
        csv.writer(out, lineterminator="\n").writerows(rows)


db = duckdb.connect(":memory:")
db.read_parquet(str(SRC / "queries.parquet")).create_view("queries")
db.read_parquet(str(SRC / "qrels.parquet")).create_view("qrels")
db.execute("""
    CREATE TEMP TABLE gold AS
    SELECT DISTINCT q.query_id, q.source, q.family_id AS target, r.family_id AS ref
    FROM queries q JOIN qrels r USING(query_id)
    WHERE q.split='test' AND r.keep AND r.date_ok
      AND r.family_earliest_publication_date < q.priority_date
      AND q.family_id <> r.family_id
""")
rows = [["lista", "fuente", "corte", "consultas", "con_acierto", "fraccion_con_acierto",
         "recall_medio", "familias_objetivo", "fraccion_acierto_peso_igual_por_familia"]]
for name, control in runs.items():
    db.read_parquet(str(SRC / (name + ".parquet"))).create_view("ranking", replace=True)
    n_raw = 4837 if ".all-us." in name else 6161
    assert db.sql("select count(*), count(distinct query_id) from ranking").fetchone() == (n_raw, n_raw)
    db.execute("""
        CREATE OR REPLACE TEMP TABLE matches AS
        SELECT g.*, coalesce(list_position(r.family_ids,g.ref),1001) AS pos
        FROM gold g JOIN ranking r USING(query_id)
    """)
    assert db.sql("select count(*) from matches").fetchone() == db.sql("select count(*) from gold").fetchone()
    for cut in (5, 10, 100):
        result = db.sql(f"""
            WITH per_query AS (
              SELECT query_id, source, target, min(pos)<={cut} AS hit,
                     avg((pos<={cut})::INT) AS recall
              FROM matches GROUP BY ALL
            ), groups AS (
              SELECT * FROM per_query UNION ALL
              SELECT query_id, 'total', target, hit, recall FROM per_query
            ), weighted AS (
              SELECT *, count(*) OVER(PARTITION BY source,target) AS n FROM groups
            )
            SELECT source, count(*), sum(hit::INT), avg(hit::INT), avg(recall),
                count(distinct target), sum(hit::INT/n)/count(distinct target)
            FROM weighted GROUP BY source ORDER BY source
        """).fetchall()
        for source, n, hits, ratio, recall, families, balanced in result:
            assert n == {"total": 4837, "ptab": 2469, "us_oa": 2368}[source]
            if cut in (10, 100) and source == "total":
                assert round(recall, 3) == control[int(cut == 100)], (name, cut, recall)
            rows.append([name, source, cut, n, hits, round(ratio, 6), round(recall, 6),
                         families, round(balanced, 6)])
            if source != 'us_oa' and cut != 10:
                print(*rows[-1])
extra = "full-system.all-us.test"
sub = SRC / "all-us.test-subset.query_ids.txt"
for path in [sub, SRC / (extra + ".parquet"), *(SRC / f"part-{i}.parquet" for i in range(4))]:
    manifest.append([path.name, path.stat().st_size, hashlib.sha256(path.read_bytes()).hexdigest()])
db.read_parquet(str(SRC / (extra + ".parquet"))).create_view("alternative")
db.read_parquet([str(SRC / f"part-{i}.parquet") for i in range(4)]).create_view("families")
ids = set(sub.read_text(encoding="utf-8").splitlines())
assert len(ids) == 1212 and ids == {r[0] for r in db.sql("select query_id from alternative").fetchall()}
db.read_parquet(str(SRC / "anticipate-0.6b.all-us.test.parquet")).create_view("base")
db.execute("""
    CREATE TEMP TABLE paired AS
    SELECT query_id, b.family_ids[:100] AS a, h.family_ids[:100] AS b
    FROM base b JOIN alternative h USING(query_id)
""")
# Verificar las dos listas hasta el mayor corte analizado antes de contar.
assert db.sql("""
    WITH results AS (
      SELECT unnest(list_concat(a,b)) AS family_id, query_id FROM paired
    )
    SELECT count(*), count(*) FILTER(WHERE earliest_publication_date IS NULL
      OR earliest_publication_date>=q.priority_date OR f.family_id=q.family_id)
    FROM results r JOIN queries q USING(query_id) LEFT JOIN families f ON f.family_id=r.family_id
""").fetchone() == (242400, 0)
comp = [["fuente", "corte", "consultas", "solo_anticipate", "solo_full_system",
         "ambos", "ninguno", "anticipate", "full_system"]]
for k in (5, 100):
    for source, n, only_a, only_b, both, neither in db.sql(f"""
        WITH flags AS (
          SELECT source, query_id, bool_or(list_contains(a[:{k}],ref)) AS x,
                 bool_or(list_contains(b[:{k}],ref)) AS y
          FROM gold JOIN paired USING(query_id) GROUP BY ALL
        )
        SELECT source,count(*),sum((x AND NOT y)::INT),sum((y AND NOT x)::INT),
               sum((x AND y)::INT),sum((NOT x AND NOT y)::INT)
        FROM flags GROUP BY source ORDER BY source
    """).fetchall():
        assert n == {"ptab": 624, "us_oa": 588}[source] == only_a + only_b + both + neither
        comp.append([source, k, n, only_a, only_b, both, neither, only_a+both, only_b+both])
        print(*comp[-1])
save("ComparacionPareada.csv", comp)
save("OrigenListas.csv", [["fichero", "bytes", "sha256"], *manifest])
save("AciertosExternos.csv", rows)
