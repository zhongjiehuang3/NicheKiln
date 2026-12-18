from core import *

# price, development, one-time cash, monthly hosting, hours upkeep, 3 case tuples of (prospects paid outreach minutes, cash spend, work min, support min, expected extra orders, variable infra)
plans = {
    'SKU': (
        59,
        16,
        0,
        6,
        2,
        [
            (20, 1, 300, 12, 75, 30, 0, 0.50),
            (20, 3, 180, 6, 35, 10, 0.20, 0.30),
            (20, 5, 120, 0, 20, 5, 0.50, 0.15),
        ],
    ),
    'CERT': (
        119,
        26,
        0,
        6,
        3,
        [
            (15, 1, 330, 12, 180, 60, 0, 0.50),
            (15, 2, 210, 6, 75, 20, 0.10, 0.30),
            (15, 4, 150, 0, 40, 10, 0.25, 0.15),
        ],
    ),
    'STORE': (
        399,
        24,
        0,
        5,
        3,
        [
            (20, 1, 270, 10, 90, 45, 0, 0.45),
            (20, 3, 165, 5, 35, 15, 0.15, 0.25),
            (20, 5, 100, 0, 20, 5, 0.35, 0.1),
        ],
    ),
    'LABEL': (
        49,
        32,
        40,
        6,
        4,
        [
            (20, 1, 270, 15, 70, 60, 0, 0.8),
            (20, 3, 150, 6, 25, 25, 0.15, 0.45),
            (20, 5, 110, 0, 15, 10, 0.35, 0.2),
        ],
    ),
    'CRAFT': (
        39,
        18,
        0,
        6,
        2,
        [
            (20, 1, 240, 12, 80, 30, 0, 0.5),
            (20, 3, 150, 5, 35, 10, 0.10, 0.25),
            (20, 5, 100, 0, 20, 5, 0.3, 0.1),
        ],
    ),
    'PICK': (
        29,
        30,
        0,
        6,
        3,
        [
            (25, 1, 210, 10, 45, 25, 0, 0.45),
            (25, 3, 130, 5, 10, 12, 0.1, 0.2),
            (25, 6, 85, 0, 3, 5, 0.25, 0.1),
        ],
    ),
    'RENT': (
        35,
        20,
        0,
        6,
        2,
        [
            (20, 1, 250, 15, 65, 30, 0, 0.5),
            (20, 3, 165, 6, 25, 15, 0.05, 0.3),
            (20, 5, 95, 0, 15, 5, 0.15, 0.15),
        ],
    ),
    'MIG': (
        19,
        84,
        50,
        10,
        6,
        [(40, 1, 240, 12, 12, 60, 0, 0.6), (40, 4, 150, 6, 2, 20, 0, 0.3), (40, 8, 90, 0, 0, 5, 0.05, 0.15)],
    ),
    'JOB': (
        24,
        48,
        30,
        8,
        4,
        [
            (25, 1, 220, 12, 15, 45, 0, 0.6),
            (25, 3, 150, 5, 5, 12, 0.05, 0.35),
            (25, 6, 80, 0, 0, 5, 0.15, 0.15),
        ],
    ),
    'PAY': (
        49,
        36,
        0,
        6,
        4,
        [
            (15, 1, 240, 12, 60, 50, 0, 0.5),
            (15, 2, 150, 6, 25, 20, 0.25, 0.3),
            (15, 4, 95, 0, 10, 10, 0.6, 0.15),
        ],
    ),
}


def inputs():
    rows = []
    for g in order[:10]:
        price, dev, init, host, up, params = plans[g]
        cn = g == 'STORE'
        for j, scenario in enumerate(['保守', '基准', '乐观']):
            leads, buyers, mins, ad, work, sup, repeat, inf = params[j]
            rows.append(
                dict(
                    opportunity_id=g,
                    product=label(g),
                    scenario=scenario,
                    currency='CNY' if cn else 'GBP',
                    local_price=price,
                    local_per_gbp=9.1 if cn else 1,
                    prospects=leads,
                    new_payers=buyers,
                    acquisition_minutes=mins,
                    acquisition_cash_gbp=ad,
                    owner_gbp_per_hour=20,
                    delivery_minutes=work,
                    support_minutes=sup,
                    refund_rate=[0.10, 0.05, 0.02][j],
                    payment_rate=([0.010, 0.008, 0.006] if cn else [0.05, 0.015, 0.015])[j],
                    payment_fixed_gbp=0 if cn else 0.20,
                    platform_rate=0,
                    api_gbp=0,
                    variable_infra_gbp=inf,
                    expected_repeat_orders_12m=repeat,
                    monthly_hosting_gbp=host,
                    monthly_upkeep_hours=up,
                    other_fixed_gbp=0,
                    build_hours=dev,
                    build_cash_gbp=init,
                    payback_months=6,
                    hours_cap_per_month=100,
                    fee_source_ids=ids('ps3.1 fx1.2' if cn else 'ps1.0'),
                    basis='研究者情景假设，固定报价直收，未交易',
                )
            )
    putcsv(S / 'scenario_inputs.csv', rows)


if __name__ == '__main__':
    inputs()
