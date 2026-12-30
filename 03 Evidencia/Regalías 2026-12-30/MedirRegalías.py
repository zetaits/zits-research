"""Reproduce el corte sin red con Python 3.10+ desde cualquier directorio."""
import csv
from collections import Counter
from datetime import date, timedelta
from decimal import Decimal as D, ROUND_HALF_UP
from math import ceil
from pathlib import Path
from statistics import median

base = Path(__file__).resolve().parent
fx = D('0.90')


def cent(n):
    return D(n).quantize(D('.01'), rounding=ROUND_HALF_UP)


def leer(nombre, sep=','):
    with (base / nombre).open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f, delimiter=sep))


def guardar(nombre, cabecera, filas):
    with (base / nombre).open('w', encoding='utf-8', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(cabecera)
        w.writerows(filas)


pond = leer('DuracionesPond.csv')
assert len(pond) == len({(r['coleccion'], r['posicion']) for r in pond}) == 182
assert sum(r['duracion_mostrada_segundos'] == '1' for r in pond) == 161
tramos = leer('DistribucionPatrones.csv')
assert len(tramos) == 61
for i, r in enumerate(tramos):
    assert sum(int(x['vendedores_tramo']) for x in tramos[i:]) == int(r['vendedores_desde_umbral'])
for t in (174, 1098, 1188):
    limites = [int(x['vendedores_desde_umbral']) for x in tramos if D(x['desde_usd_incluido']) in
               (t//50*50, t//50*50+50)]
    print('Ventas USD, vendedores posibles', t, min(limites), max(limites))

serie = leer('SeriesCanva.csv', ';')
jp = [D(r['declarado']) / D('184.09') for r in serie if r['autor'] == 'Nekomaru']
assert len(jp) == 7
for r in serie:
    eur = D(r['declarado']) * fx if r['moneda'] == 'USD' else D(r['declarado'])/D('184.09')
    assert cent(eur) == D(r['eur_declarado_sim']), r
dig = next(r for r in serie if r['regalias_aisladas'] != 'ND')
reg = D(dig['declarado']) - D(dig['bonos'])
assert reg == D(dig['regalias_aisladas'])
print('Canva media, sin diciembre, mediana, peso final %',
      *map(cent, (sum(jp)/7, sum(jp[:-1])/6, median(jp), jp[-1]*100/sum(jp))))
# No se infiere que los importes de Japón se devengasen o pagasen en estas fechas.
# Contrafactual español con abono el 15 del mes siguiente, gastos al abrir el mes.
caja = []
for inicial in (1250, 2000):
    saldo = pico = D(inicial)
    pendiente = D(0)
    for i, importe in enumerate(jp + [D(0)]):
        coste = 30 if i < 7 else 0
        saldo -= coste
        caida = pico - saldo
        abono = pendiente if pendiente >= 25*fx else D(0)
        saldo += abono
        pendiente += cent(importe)-abono
        pico = max(pico, saldo)
        mes = f'2025-{6+i:02}' if i < 7 else '2026-01'
        caja.append([inicial, mes, coste, cent(importe), abono, saldo, pendiente, caida])
guardar('CajaPlantillas.csv', ['banca', 'mes', 'gasto_inicio', 'devengo_sim_eur', 'abono_sim_eur',
                               'saldo_caja', 'pendiente', 'caida_caja_antes_abono'], caja)

unidad = (6*(1-D('.035')-D('.029')-D('.0199'))-D('.30'))*fx*D('.97')
assert unidad == D('4.5366318')
casos = [
    ('Pond5 licencia 4 USD', 4*D('.30')*fx, 0),
    ('Pond5 licencia 2 USD', 2*D('.30')*fx, 0),
    ('Canva junio total por uso', reg*fx/int(dig['usos']), 0),
    ('Canva junio suma por uso', D('67.06')*fx/468, 0),
    ('Canva otro testimonio por uso', 280*fx/10000, 0),
    ('Ravelry sin estreno', unidad, 0),
    ('Ravelry muestra y edición básica', unidad, 71*fx),
    ('Ravelry muestra y dos horas de edición', unidad, 106*fx),
    ('DriveThru PDF 4.99 USD', D('4.99')*D('.65')*fx, 0),
    ('DriveThru PDF 2 USD', 2*D('.65')*fx, 0),
    ('NYT 15x15 aceptado', 750*fx, 0),
    ('NYT 21x21 aceptado', 2250*fx, 0),
]
resultados = []
for canal, margen, extra in casos:
    resultados.append([canal, margen.quantize(D('0.00000001')), extra,
                       *(ceil((t+c+extra)/margen) for c in (0, 30) for t in (100, 800))])
guardar('EscalaRegalías.csv', ['caso', 'eur_unidad', 'produccion_mes', 'meta100', 'meta800',
                               'meta100_con30', 'meta800_con30'], resultados)

firmas = leer('FirmasDomingo.csv')
assert len(firmas) == 30
autores = Counter()
credito = Counter()
for i, r in enumerate(firmas):
    assert date.fromisoformat(r['fecha']) == date(2026, 1, 4) + timedelta(days=7*i)
    ids = [r['firma1']] + ([r['firma2']] if r['firma2'] else [])
    for firma in ids:
        autores[firma] += 1
        credito[firma] += D(1)/len(ids)
assert sum(credito.values()) == 30
print('Domingos, 21x21, firmas, autores, distribución',
      len(firmas), sum(r['ancho']==r['alto']=='21' for r in firmas),
      sum(autores.values()), len(autores), Counter(autores.values()))
print('Máximo de equivalentes y media favorable EUR', max(credito.values()), cent(max(credito.values())*2250*fx/7))
