"""Índice de títulos locales. No usa la red ni lee etiquetas. Python 3.11+."""
import argparse
import hashlib
from pathlib import Path
import shutil
import sqlite3
import time
import zipfile

HASHES = {
    "g_patent.tsv.zip": "f74fbde4b2adbf980b8e4ed5394f16d2",
    "pg_granted_pgpubs_crosswalk.tsv.zip": "b807853202928f61f7b7f23b48f281a7",
    "pg_published_application.tsv.zip": "8877f51ca40a909ad1ff9b5e24096dab"
}
BASE = 100_000_000_000


def unpack(root, name):
    """Verificar las tres descargas de Zenodo y extraer únicamente la tabla."""
    archive = root / (name+".tsv.zip")
    with archive.open('rb') as f:
        if hashlib.file_digest(f, 'md5').hexdigest() != HASHES[archive.name]:
            raise ValueError(f"Tamaño o contenido inesperado en {archive}")
    data = archive.with_suffix('')
    with zipfile.ZipFile(archive) as z, z.open(data.name) as src, data.open("wb") as to:
        shutil.copyfileobj(src, to)


def source(root, name):
    path = (root/(name+".tsv")).as_posix().replace("'", "''")
    return f"""read_csv('{path}', delim='\t', quote='"', escape='"', header=true,
               all_varchar=true, strict_mode=false, null_padding=true, parallel=false)"""


def bibliography(root):
    # No filtrar pg por 'utility'. El archivo temprano también usa 'new'.
    return f"""
    select try_cast(patent_id as bigint) id, patent_date as fecha,
           trim(patent_title) titulo from {source(root, 'g_patent')}
    where patent_type='utility' and withdrawn='0'
    union all
    select try_cast(pgpub_id as bigint), published_date, trim(application_title)
    from {source(root, 'pg_published_application')}
    where wipo_kind='A1'"""


def connect(root):
    import duckdb
    return duckdb.connect(config={'threads': 3, 'memory_limit': '1200MB',
                                  'temp_directory': str(root/'spill')})


def build(root):
    start = time.perf_counter()
    dest = root/'titulos.sqlite'
    if dest.exists():
        raise FileExistsError(dest)
    for name in HASHES:
        unpack(root, name.removesuffix('.tsv.zip'))
    db = connect(root)
    rows = db.execute(f"""
        select cast(strftime(try_cast(fecha as date),'%Y%m%d') as bigint)*{BASE}+id as clave,
               titulo from ({bibliography(root)})
        where id between 1 and {BASE-1} and length(titulo)>0
        and try_cast(fecha as date) between date '1976-01-01' and date '2024-12-31'
        order by clave""")
    tmp = dest.with_suffix('.partial')
    if tmp.exists():
        raise FileExistsError(tmp)
    s = sqlite3.connect(tmp)
    try:
        s.execute('pragma temp_store=memory')
        s.execute('pragma cache_size=-128000')
        s.execute("create virtual table docs using fts5(titulo,tokenize='porter unicode61')")
        n = 0
        while batch := rows.fetchmany(50_000):
            s.executemany('insert into docs(rowid,titulo) values(?,?)', batch)
            n += len(batch)
            if n % 1_000_000 == 0:
                s.commit()
                print(n, round(time.perf_counter()-start, 2), flush=True)
        s.commit()
        print('Filas', n, 'segundos', round(time.perf_counter()-start, 2))
    finally:
        s.close()
        db.close()
    tmp.rename(dest)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('carpeta', type=Path)
    build(parser.parse_args().carpeta)
