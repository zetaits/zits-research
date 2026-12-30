import csv
from math import ceil, floor
from pathlib import Path

VAT = 0.21
REFERRAL = 0.15
FULFILMENT = 3.26 * 1.02
PREP = 0.85
INBOUND = 0.45
STORAGE = 0.18
INCIDENT_PROVISION = 0.60
MONTHLY_FIXED = 39 + 30


def contribution(sale, buy):
    return (
        sale / (1 + VAT) - sale * REFERRAL - buy - PREP
        - INBOUND - FULFILMENT - STORAGE - INCIDENT_PROVISION
    )


def calculate(bank, name, sale, buy, days):
    reserve = ceil(days / 30) * MONTHLY_FIXED * (1 + VAT)
    upfront = (buy + PREP + INBOUND) * (1 + VAT)
    units = floor((bank - reserve) / upfront)
    margin = contribution(sale, buy)
    sales_per_month = units * 30 / days
    required_800 = ceil((800 + MONTHLY_FIXED) / margin)
    sunk_cost = buy + PREP + INBOUND
    committed_fixed = MONTHLY_FIXED * days / 30
    return {
        "banca_eur": bank,
        "caso": name,
        "pvp_iva_eur": sale,
        "compra_sin_iva_eur": buy,
        "dias_caja": days,
        "unidades_ciclo": units,
        "contribucion_eur": round(margin, 2),
        "neto_mensual_eur": round(sales_per_month * margin - MONTHLY_FIXED, 2),
        "ventas_mes_para_100": ceil((100 + MONTHLY_FIXED) / margin),
        "ventas_mes_para_800": required_800,
        "banca_para_800_eur": ceil(ceil(required_800 * days / 30) * upfront + reserve),
        "margen_para_800_eur": round((800 + MONTHLY_FIXED) / sales_per_month, 2),
        "resultado_ciclo_rebaja_10_eur": round(units * contribution(sale * .90, buy) - MONTHLY_FIXED * days / 30, 2),
        "resultado_ciclo_rebaja_20_eur": round(units * contribution(sale * .80, buy) - MONTHLY_FIXED * days / 30, 2),
        "baja_total_neto_sin_retirada_eur": round(units * (buy + PREP + INBOUND) + MONTHLY_FIXED * days / 30, 2),
        "mes_sin_ventas_sin_baja_stock_eur": -MONTHLY_FIXED,
        **{
            f"perdida_ciclo_recuperacion_neta_{rate}_eur": round(
                units * sunk_cost * (1 - rate / 100) + committed_fixed, 2
            )
            for rate in (50, 80)
        },
    }


def main():
    rows = [
        calculate(bank, name, sale, buy, days)
        for bank in (1250, 2000)
        for name, sale, buy in (("base", 25, 9), ("favorable", 27, 8))
        for days in (30, 45, 60)
    ]
    with Path(__file__).with_name("EscenariosFBA.csv").open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=rows[0])
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    main()
