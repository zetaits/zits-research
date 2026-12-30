import tempfile
import unittest
from pathlib import Path

from evaluar import evaluate, metrics, positions
from importar import combine
from zpa import DATA, accepted, index, publication, read, search, sort_case, write


T = dict(caso="A", objetivo="US987654B1", corte="2000-01-01", publicacion="2002-01-01",
         consulta="car handle", alternativa="door")


def record(pub="US123456A", dt="1999-01-01", route="web"):
    return dict(caso="A", publicacion=pub, fecha=dt, titulo="car handle", via=route, posicion=9)


class TestZPA(unittest.TestCase):
    def test_identifiers(self):
        self.assertEqual(publication("EP123456A1"), "EP123456")
        self.assertNotEqual(publication("EP123456"), publication("US123456"))
        with self.assertRaises(ValueError):
            publication("123456")

    def test_filters(self):
        for r, reason in [(record(T["objetivo"]), "objetivo"), (record(dt=""), "sin_fecha"),
                          (record(dt=T["corte"]), "tardia"), (record(route="citada"), "citada")]:
            docs, reasons = accepted(T, [r])
            self.assertFalse(docs)
            self.assertEqual(reasons[reason], 1)
        self.assertFalse(accepted(T, [record(), record(route="citada")])[0])

    def test_conflict(self):
        self.assertEqual(accepted(T, [record(), record(dt="1998-01-01")])[1]["ambiguo"], 1)
        self.assertEqual(accepted(T, [record(), record("US123456B2")])[1]["ambiguo"], 1)
        with self.assertRaises(ValueError):
            accepted(T, [record("US20030080878A1")])

    def test_dedup_and_position(self):
        rows, _ = sort_case(T, [record(), record(route="similar"), record(dt="")])
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["web"], 9)
        self.assertEqual(positions(rows, {"US123456"})["web"], 1)
        self.assertEqual(positions(rows, set())["bm25"], "")

    def test_empty(self):
        self.assertEqual(sort_case(T, [])[0], [])
        self.assertEqual(metrics("web", ["", 2])["mrr"], .25)

    def test_import(self):
        with tempfile.TemporaryDirectory() as folder:
            p = Path(folder)
            write(p/"ObjetivosZPA.csv", list(T), [T])
            (p/"EntradasZPA.csv").write_text("caso,via,archivo\nA,web,in.csv\n")
            (p/"in.csv").write_text('query\nid,title,publication date\nUS-123456-A,"car, handle",1999-01-01\n')
            combine(p)
            self.assertEqual(read(p/"CandidatosZPA.csv")[0]["publicacion"], "US123456A")
            with self.assertRaises(FileExistsError):
                combine(p)

    def test_frozen_capture(self):
        with tempfile.TemporaryDirectory() as folder:
            p = Path(folder)
            search(index(read(DATA/"ObjetivosZPA.csv"), "caso"), read(DATA/"CandidatosZPA.csv"), p)
            evaluate(DATA, p)
            for name in ("Orden", "Filtros", "Metricas", "Evaluacion", "RevisionFechas"):
                f = name+"ZPA.csv"
                self.assertEqual(read(p/f), read(DATA/f))
            self.assertEqual(len(read(p/"OrdenZPA.csv")), 359)
            (p/"OrdenZPA.csv").write_text("caso,puesto\n")
            with self.assertRaises(ValueError):
                evaluate(DATA, p)


if __name__ == "__main__":
    unittest.main()
