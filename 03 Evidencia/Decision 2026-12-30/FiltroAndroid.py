"""Reproduce el filtro de H20 sin red. No asigna valor a pujas en curso."""
import csv
from pathlib import Path
from decimal import Decimal as D
from collections import Counter

with Path(__file__).with_name('OfertasAndroid.csv').open(encoding='utf-8-sig') as f:
    filas = list(csv.DictReader(f, delimiter=';'))
print(len(filas), Counter(f['tipo'] for f in filas))
ofertas = [f for f in filas if f['tipo'] == 'Asking price']
for banca in (1250, 2000):
    for cambio in map(D, ('0.80','0.90','1.00')):
        for alta in (25, 0):
            limite = D(banca)/10
            caben = [f for f in ofertas if (int(f['precio_o_puja_usd']) + alta)*cambio <= limite]
            datos = [D(f['beneficio_mensual_usd'])*cambio for f in caben if f['beneficio_mensual_usd'] != 'ND']
            print(f'Banca {banca}, EUR/USD {cambio}, alta {alta} USD: {len(caben)} ofertas, {len(datos)} con cifra, máximo declarado {max(datos,default="ND")} EUR/mes')
            for objetivo in (100,800):
                assert not any(b >= objetivo for b in datos), (banca, cambio, alta)
print('Mayor beneficio declarado en ofertas con desembolso compatible con el filtro inferior a 100 EUR/mes en todos los escenarios con dato.')
