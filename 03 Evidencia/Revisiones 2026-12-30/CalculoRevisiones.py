"""Python 3 sin conexión. Simula abono el mes de la primera publicación. No son pagos observados."""
from pathlib import Path
from statistics import median, mean
from math import ceil
import csv
from datetime import date

root = Path(__file__).parent

def read(name):
    with (root/name).open(encoding="utf-8-sig") as src:
        return list(csv.DictReader(src))

sample = read("MuestraRevisiones.csv")
raw = read("HorasRevisiones.csv")
months = [f"{2025 + i//12}-{i%12+1:02d}" for i in range(8, 23)]
assert len(months) == 15 and months[-1] == "2026-11"
assert len(set(s["revisor"] for s in sample)) == len(sample)
print("Días informe-depósito", date(2025,9,4)-date(2025,7,2))
print("Datos de proyecto completos o pendientes / invitados", 15/151)
print("Saldo a 2 meses sin ingresos", [b-2*118.64 for b in (1250,2000)])
with (root/"EscenariosRevisiones.csv").open("w",encoding="utf-8",newline="") as out:
    w = csv.writer(out,lineterminator="\n")
    w.writerow("estudio mes_unico_simulado horas_min CHF EUR_tras_cambio EUR_hora_sin_fijo fijosEUR unidades100 unidades800 media15 mediana15 peor15 meses800 meses_sin_abono peor_trimestre caja1250_final caja2000_final".split())
    for s in sample:
        if s["estado"] != "completa":
            continue
        key = s["estudio"]
        m = s["primera_publicacion_osf_utc"][:7]
        hours = sum(int(t["minutos"]) for t in raw if t["estudio"] == key)/60
        assert m in months
        print(key, hours, m, "días ficha-depósito", date.fromisoformat(s["primera_publicacion_osf_utc"][:10])-date.fromisoformat(s["alta_ficha"]))
        for chf in (250,500,1000,1250):
            unit = round(chf * 1.05 * .98,2)
            for fixed in (30,118.64):
                net = [unit*(n==m)-fixed for n in months]
                row = [key,m,hours,chf,unit,unit/hours,fixed,ceil((100+fixed)/unit),ceil((800+fixed)/unit),
                       mean(net),median(net),min(net),sum(x>=800 for x in net),len(net)-1,
                       min(sum(net[i:i+3]) for i in range(13)),1250+sum(net),2000+sum(net)]
                w.writerow([round(x,2) if isinstance(x,float) else x for x in row])
