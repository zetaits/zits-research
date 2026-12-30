import sqlite3
import tempfile
import unittest
from pathlib import Path
from time import perf_counter

from buscar_ii import BASE, DATA, query, select, top
from contraste_ii import check_order, compare, validate_capture
from zpa import index, read, write


class TestPhaseTwo(unittest.TestCase):
    def test_strict_cutoff(self):
        db = sqlite3.connect(':memory:')
        try:
            db.execute("create virtual table docs using fts5(titulo,tokenize='porter unicode61')")
            db.executemany("insert into docs(rowid,titulo) values(?,?)",
                           [(d*BASE+123456,'maps') for d in (19990101,20000101,20000102)])
            rows = top(db,'map','2000-01-01',perf_counter()+10)
            self.assertEqual([x[0]//BASE for x in rows],[19990101])
            with self.assertRaises(ValueError):
                query("of and")
        finally:
            db.close()

    def test_families(self):
        rows = [(19990101*BASE+i,'map',-1) for i in range(123450,123454)]
        fam = {'US123450':3, 'US123451':3, 'US123452':4, 'US123453':4}
        for method,n in [('control',2),('asistida',1)]:
            found = list(select(rows,method,{'US123450'},fam))
            self.assertEqual(len(found),n)
            self.assertEqual(found[0]['referencia'],'US123452')

    def test_completeness(self):
        targets = index(read(DATA/'CohorteII.csv'),'caso')
        self.assertEqual(len(targets),20)
        self.assertEqual(len(validate_capture(targets,DATA)),40)
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            for name in ('TiemposII','OrdenII','CoberturaII'):
                file = name+'.csv'
                (out/file).write_bytes((DATA/file).read_bytes())
            compare(DATA,out)
            for name in ('MetricasII.csv','EvaluacionII.csv'):
                self.assertEqual(read(out/name),read(DATA/name))
            rows = read(out/'OrdenII.csv')
            write(out/'OrdenII.csv',list(rows[0]),rows[:-1])
            with self.assertRaises(ValueError):
                validate_capture(targets,out)
            rows[0]['fecha'] = targets[rows[0]['caso']]['corte']
            with self.assertRaises(ValueError):
                check_order(targets,rows)

    def test_diagnosis(self):
        rows = read(DATA/'DiagnosticoII.csv')
        self.assertEqual(len(rows),40)
        for r in rows:
            if r['estado']=='peor que 100':
                self.assertGreater(float(r['bm25']),float(r['umbral_100']))
            elif r['estado']=='sin términos':
                self.assertFalse(r['bm25'])
            else:
                self.assertEqual(r['estado'],'excluido')


if __name__=='__main__':
    unittest.main()
