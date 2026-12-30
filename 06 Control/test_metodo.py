"""Pruebas locales del bloque de metodología y separación de puntuaciones."""
import unittest
from actualizar import method, score


class MethodTest(unittest.TestCase):
    def setUp(self):
        self.data = dict(estado="Pendiente", fase="En investigación",
                         via="Capacidad suficiente", competencia="No excluyente",
                         capacidad="Sin dato de volumen", filtro_1250="pendiente")

    def test_legacy_record(self):
        self.assertIsNone(method({"estado": "Pendiente"}))

    def test_ordinary_access_does_not_award_points(self):
        self.assertEqual(method(self.data)[1], "Capacidad suficiente")
        self.assertIsNone(score(self.data, "1250"))

    def test_incomplete_block(self):
        for key in ("fase", "via", "competencia", "capacidad"):
            data = self.data.copy()
            del data[key]
            with self.subTest(key=key), self.assertRaises(ValueError):
                method(data)

    def test_inconsistent_state(self):
        for fields in ({"fase": "Descartada"}, {"estado": "Descartado para el objetivo"},
                       {"fase": "Validada"}, {"via": "Popularidad"}, {"fase": "Desconocida"}):
            with self.subTest(fields=fields), self.assertRaises(ValueError):
                method(self.data | fields)

    def test_validated_case_requires_separate_filters(self):
        case = self.data | dict(estado="Complemento", confianza="alta", fase="Validada",
                                filtro_2000="superado", caida_2000="7",
                                notas_2000="[2,2,4,2,2,2,2,4]")
        self.assertEqual(method(case)[0], "Validada")
        self.assertIsNone(score(case, "1250"))
        self.assertEqual(score(case, "2000"), (60.0, 7.0))
        with self.assertRaises(ValueError):
            method(case | {"confianza": "baja"})


if __name__ == "__main__":
    unittest.main()
