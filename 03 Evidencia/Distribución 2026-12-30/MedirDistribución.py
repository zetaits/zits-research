"""Contraste sin red de las capturas del 30-12-2026. Python 3.10+."""
import csv
from collections import Counter, defaultdict
from decimal import Decimal as D, ROUND_HALF_UP
from statistics import median
from math import ceil
from pathlib import Path

base = Path(__file__).resolve().parent
fx = D('0.90')


def dinero(n):
    return D(n).quantize(D('.01'), rounding=ROUND_HALF_UP)


def leer(nombre, sep=','):
    with (base / nombre).open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f, delimiter=sep))


def guardar(nombre, cabecera, filas):
    with (base / nombre).open('w', encoding='utf-8', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(cabecera)
        w.writerows(filas)


# Comprobar todas las filas, incluido el fijo de un cliente de Wowza.
for r in leer('PreciosAMI.csv', ';'):
    p, s = D(r['software_usd_h']), D(r['fijo_usd_mes'])
    for t in (100, 800):
        h = ceil(((t + 30) / (fx * D('.80')) - s) / p)
        assert h == int(r[f'horas_{t}_sim']), r
    assert dinero((720*p+s)*fx*D('.8')-30) == D(r['neto_sim_720h_eur']), r

m = D('.19') * fx * D('.8')
for dias, prueba, n in [(30, 0, 9), (30, 14, 9), (28, 0, 9), (30, 0, 8)]:
    horas = (dias-prueba)*24*n
    print('AMI', dias, prueba, n, horas, dinero(horas*m-30))

filas = []
for canal, unidad, costes in [
    ('Avenza histórico', D('9.99')*D('.35'), [0]),
    *((f'Unity {p} USD', p*fx*D('.70')*D('.97'), [0, 30]) for p in (10, 7, 5)),
    ('AMI hora', m, [30]),
    ('Aportaciones USD al 100%', fx, [0]),
    ('Aportaciones USD al 25%', fx/4, [0]),
]:
    for c in costes:
        filas.append([canal, unidad, c, *(ceil((t+c)/unidad) for t in (100, 800))])
guardar('UmbralesDistribución.csv', ['caso', 'eur_unidad', 'fijos_eur', 'para100', 'para800'], filas)

# Un solo lado del asiento. Cero representa ausencia de débito en este libro.
libro = leer('LibroThanks.csv')
assert len(libro) == len({r['id'] for r in libro}) == 90
meses = ['2025-12'] + [f'2026-{i:02}' for i in range(1, 12)]
datos = defaultdict(Counter)
for r in libro:
    mes = r['utc'][:7]
    assert mes in meses and r['tipo'] == 'CONTRIBUTION' and r['divisa'] == 'USD'
    assert int(r['centimos']) < 0 and r['destino']
    datos[r['destino']][mes] -= int(r['centimos'])
filas = []
for nombre, importes in sorted(datos.items(), key=lambda par: -sum(par[1].values())):
    usd = [D(importes[x])/100 for x in meses]
    eur = [v*fx for v in usd]
    filas.append([nombre, *usd, sum(usd), dinero(sum(eur)/12), dinero(median(eur)),
                  dinero(min(eur)), dinero(max(eur)), eur.count(0),
                  sum(v >= 100 for v in eur), sum(v >= 800 for v in eur)])
guardar('ProyectosThanks.csv', ['destino', *meses, 'total_usd', 'media_eur', 'mediana_eur',
                                'min_eur', 'max_eur', 'ceros', 'ge100', 'ge800'], filas)
total = sum(r[-8] for r in filas)
print('proyectos, USD, cuota top 3 %', len(filas), total, dinero(sum(r[-8] for r in filas[:3])*100/total))
print('meses presentes, ceros, >=100, >=800', Counter(12-r[-3] for r in filas),
      *(sum(r[i] for r in filas) for i in [-3, -2, -1]))
print('destinos con media >=100, >=800', *(sum(r[-8]*fx >= t*12 for r in filas) for t in (100, 800)))
print('máximo meses >=100 y >=800', *(max(r[i] for r in filas) for i in (-2, -1)))
for r in filas[:5]:
    print(r[0], *r[-8:])
