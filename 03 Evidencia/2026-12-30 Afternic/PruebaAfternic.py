"""Reproduce escenarios deterministas sin red. Supuestos en ConsultasAfternic.txt."""
import csv
from math import ceil, floor
from pathlib import Path
from statistics import median

carpeta = Path(__file__).parent
with (carpeta / 'OperadoresAfternic.csv').open(encoding='utf-8') as archivo:
    datos = {(r['operador'], r['variable']): float(r['valor']) for r in csv.DictReader(archivo)}

cambio = 0.90
coste = 11.81 * cambio
precio = datos['Cush', 'contrato']
plazo = int(datos['Cush', 'plazo'])
comision = 0.15 - 0.05
cuota = (precio - max(15, precio * comision)) * cambio / plazo
retraso = 2
assert round(cuota, 2) == 81 and plazo == 24
print('Cancelaciones registradas (%)', round(100 * datos['NameBio', 'cancelados'] /
                                              datos['NameBio', 'contratos'], 2))
neto_ref = datos['Bob Hawkes', 'cobrado_tras_comision'] * cambio - coste
for meta in (100, 800):
    cantidad = ceil(meta * 12 / neto_ref)
    print('Referencia multicanal', meta, cantidad, round(cantidad * coste, 2))

with (carpeta / 'CajaAfternic.csv').open('w', encoding='utf-8', newline='') as archivo:
    salida = csv.writer(archivo, lineterminator='\n')
    salida.writerow(['banca_eur', 'caso', 'lote_inicial', 'mes', 'cuotas_recibidas',
                     'ingreso_eur', 'coste_eur', 'neto_eur', 'caja_eur',
                     'caida_pct_salida_nula', 'meses_sin_ingreso_seguidos'])
    for banca in (1250, 2000):
        lote = floor(0.10 * banca / coste)
        alta = lote * coste
        minimo100, minimo800 = [ceil((meta + alta / 12) / cuota) for meta in (100, 800)]
        assert minimo800 <= lote
        print('Banca, lote, coste, contratos 100/800, equivalente Hawkes mensual',
              banca, lote, round(alta, 2), minimo100, minimo800, round(lote * neto_ref / 12, 2))
        for caso in ('caducar', 'renovar_una_vez', 'uno_impaga', 'meta', 'meta_menos_uno'):
            caja = maximo = banca
            racha = 0
            netos = []
            for mes in range(1, retraso + plazo + 2):
                gasto = alta if mes == 1 or (caso == 'renovar_una_vez' and mes == 13) else 0
                pagos = 0
                if 1 <= mes - retraso <= plazo:
                    if caso == 'uno_impaga':
                        pagos = int(mes - retraso <= 3)
                    if caso.startswith('meta'):
                        pagos = minimo800 - int(caso == 'meta_menos_uno' and mes - retraso > 3)
                ingreso = cuota * pagos
                racha = 0 if pagos else racha + 1
                netos.append(ingreso - gasto)
                caja += netos[-1]
                maximo = max(maximo, caja)
                salida.writerow([banca, caso, lote, mes, pagos, round(ingreso, 2),
                                 round(gasto, 2), round(netos[-1], 2), round(caja, 2),
                                 round(100 * (1 - caja / maximo), 3), racha])
            assert abs(caja - banca - sum(netos)) < 1e-8
            print('Año 1, media/mediana/peor/meses >=800', caso, round(sum(netos[:12])/12, 2),
                  median(netos[:12]), round(min(netos[:12]), 2), sum(x >= 800 for x in netos[:12]))
