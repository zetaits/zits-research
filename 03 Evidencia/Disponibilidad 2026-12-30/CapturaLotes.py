"""Lectura manual opcional. No sobrescribe la muestra fechada."""
import sys
import csv
import io
import urllib.parse
import urllib.request
from pathlib import Path

URL = "https://analisi.transparenciacatalunya.cat/resource/ybgg-dgi6.csv"
QUERY = """select codi_organ,codi_expedient,numero_lot,procediment,denominacio,
descripcio_lot,codi_cpv,data_publicacio_anunci,termini_presentacio_ofertes,
data_publicacio_adjudicacio,pressupost_licitacio_sense,pressupost_licitacio_sense_1,
import_adjudicacio_sense,ofertes_rebudes,resultat,enllac_publicacio,id_intern
where data_publicacio_adjudicacio >= '2025-12-01'
and data_publicacio_adjudicacio < '2026-12-01'
and fase_publicacio='Adjudicació' and tipus_contracte='Subministraments'
and pressupost_licitacio_sense between 0.01 and 2000
and data_publicacio_anunci is not null
order by data_publicacio_adjudicacio,codi_organ,codi_expedient,numero_lot,id_intern
limit 5000"""

if __name__ == "__main__":
    # El identificador del proveedor solo se usa en memoria para medir repetición.
    q = QUERY.replace(",id_intern\n", ",id_intern,identificacio_adjudicatari\n")
    with urllib.request.urlopen(URL+"?"+urllib.parse.urlencode({"$query": q}), timeout=60) as f:
        rows = list(csv.DictReader(io.StringIO(f.read().decode("utf-8-sig"))))
    assert 0 < len(rows) < 5000
    ids = {}
    for row in rows:
        key = row.pop("identificacio_adjudicatari").strip().upper()
        row["grupo"] = ids.setdefault(key, len(ids)+1) if key else ""
    with Path(sys.argv[1]).open("x", encoding="utf-8", newline="") as dest:
        w = csv.DictWriter(dest, rows[0], lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
