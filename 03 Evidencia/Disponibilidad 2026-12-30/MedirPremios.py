"""Genera escenarios por nombre literal y mes de anuncio, nunca fechas de remesa."""
from collections import Counter, defaultdict
from statistics import median
from fractions import Fraction
from ContrasteDisponibilidad import MONTHS, read, save

raw = read("PremiosPublicados.csv")
# Misma convocatoria US 12265715 y mismas referencias ganadoras.
# Conservar la publicación más temprana, sin sumar la segunda.
prizes = [r for r in raw if r["anuncio"]!="Gaea 715 repetido"]
assert len(prizes)==len(raw)-1
pages = read("PaginasPremios.csv")
assert len(pages)==12 and sum(int(p["entradas"]) for p in pages)==60
assert len({(p["fecha"],p["anuncio"]) for p in prizes})==len(prizes)
allocation = defaultdict(Counter)
solo = Counter()
groups = shared = 0
for event in prizes:
    teams = event["grupos_separados_por_barra"].split("|")
    month = event["fecha"][:7]
    assert month in MONTHS
    amount = Fraction(int(event["fondo_usd"]),len(teams))
    for team in teams:
        names = team.replace("Josh Beck","Joshua Beck").split("+")
        groups += 1
        shared += len(names)>1
        for name in names:
            allocation[name][month] += amount/len(names)
            if len(names)==1:
                solo[name]+=amount

total = sum(int(r["fondo_usd"]) for r in prizes)
assert sum(sum(row.values()) for row in allocation.values())==total
print("Anuncios, grupos, compartidos, nombres y USD",len(prizes),groups,shared,len(allocation),total)
out=[["nombre",*MONTHS,"usd_total","usd_solo","meses_sin_anuncio",
      "media_eur","mediana_eur","meses_800","media_sin_mejor_mes_sobre_12_eur"]]
for name,row in sorted(allocation.items(),key=lambda x:-sum(x[1].values())):
    usd=[row[m] for m in MONTHS]
    eur=[float(x)*.90*.97-30 for x in usd]
    out.append([name,*[round(float(x),2) for x in usd],round(float(sum(usd)),2),
                int(solo[name]),usd.count(0),round(sum(eur)/12,2),round(median(eur),2),
                sum(x>=800 for x in eur),round((sum(eur)-max(eur)-30)/12,2)])
save("MesesPremios.csv",out)
print(*out[1:4],sep="\n")

# Desplazar el reparto hipotético del nombre mejor situado, sin adelantar pagos.
cash=[["banca","demora_meses","fijo","mes","entrada","caja","pendiente",
       "caida_caja_pct","caida_si_cobrable_pct"]]
leader=out[1]
assert leader[0]=="Umesh Kumar" and leader[13]==16000 and total==51000
for bank in (1250,2000):
    for lag in (0,2):
        for fixed in (30,118.64):
            balance=peak=peak_due=bank
            due=[]
            for i,month in enumerate(MONTHS):
                due.append(leader[i+1]*.90*.97)
                money=due.pop(0) if len(due)>lag else 0
                balance+=money-fixed
                peak=max(peak,balance)
                assets=balance+sum(due)
                peak_due=max(peak_due,assets)
                cash.append([bank,lag,fixed,month,round(money,2),round(balance,2),
                             round(sum(due),2),round(100*(1-balance/peak),3),
                             round(100*(1-assets/peak_due),3)])
save("CajaPremios.csv",cash)
