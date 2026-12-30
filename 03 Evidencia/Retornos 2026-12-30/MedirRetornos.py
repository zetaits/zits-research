"""Corte descriptivo y umbrales hipotéticos de H59. Python 3.10+ sin red."""
import csv
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent


def read():
    with (HERE / 'CorteRetornos.csv').open(encoding='utf-8-sig', newline='') as fd:
        data = list(csv.DictReader(fd))
    assert len(data) == len({row['fila'] for row in data}) == 9
    return data


def write(name, rows):
    with (HERE / name).open('w', encoding='utf-8', newline='') as fd:
        csv.writer(fd, lineterminator='\n').writerows(rows)


def describe(data):
    routes = Counter((r['origen'], r['destino']) for r in data)
    assert len(routes) == 8 and routes['Madrid', 'Valencia'] == 2
    assert not any((d, o) in routes for o, d in routes)
    rows = [['grupo', 'cargas', 'rutas', 'ningun_contacto', 'plazas_teoricas',
             'plazas_restantes', 'accesibles_para_una_empresa_nueva_por_cupo']]
    for group, test in [
        ('todas', lambda r: True),
        ('hasta_400_km', lambda r: int(r['km_indicados']) <= 400),
        ('mas_400_km', lambda r: int(r['km_indicados']) > 400),
        ('corredor_repetido', lambda r: routes[r['origen'], r['destino']] > 1),
    ]:
        sample = [r for r in data if test(r)]
        counts = [int(r['empresas_con_contacto']) for r in sample]
        assert all(0 <= n <= 4 for n in counts)
        slots = 4 * len(counts)
        rows.append([group, len(counts), len({(r['origen'], r['destino']) for r in sample}),
                     counts.count(0), slots, slots-sum(counts), sum(n < 4 for n in counts)])
    assert rows[1][3:] == [8, 36, 35, 9]
    write('CuposRetornos.csv', rows)


def ceil_div(a, b):
    return -(-a // b)


def stress():
    # Márgenes después de todos los costes variables salvo el contacto. Sin promociones.
    rows = [['margen_precontacto_eur', 'contactos_por_cierre', 'tarifa', 'validos_mes',
             'objetivo_eur', 'cierres_minimos', 'contactos_necesarios', 'resultado_eur']]
    for margin in (30, 60, 100):
        for ratio in (1, 2, 4, 8):
            for plan, fixed, unit in [('PRO', 4990, 0), ('individual', 0, 990)]:
                contribution = margin * 100 - ratio * unit
                for target in (100, 800):
                    if contribution <= 0:
                        rows.append([margin, ratio, plan, 'ND', target, 'inviable', 'ND', 'ND'])
                        continue
                    jobs = ceil_div(target * 100 + fixed, contribution)
                    net = jobs * contribution - fixed
                    assert net >= target * 100 > net - contribution
                    rows.append([margin, ratio, plan, 'ND', target, jobs, jobs * ratio,
                                 f'{net/100:.2f}'])
    write('UmbralesRetornos.csv', rows)
    for bank in (1250, 2000):
        # Tasa catalana hipotética y PRO, sin otros fijos ni cobros.
        print(bank, 'primer exceso de caída desde inicio',
              (bank * 10 - 6590) // 4990 + 1, 'mes')
        print(bank, 'anticipos simultáneos de 250 EUR', (bank * 100 - 6590 - 4990) // 25000)


if __name__ == '__main__':
    describe(read())
    stress()
