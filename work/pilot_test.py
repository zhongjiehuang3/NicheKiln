"""Pure arithmetic fixtures, never written into the evidence or a customer log."""

import sys, copy
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'outputs/ai-business-lab/tools'))
from pilot import *

n = 0


def check(ok, msg):
    global n
    if not ok:
        raise RuntimeError(msg)
    n += 1


def make(g):
    ds, N, goal, pr, cap, mins, limit, req, fx = gates[g]
    rows = []
    for i in range(N):
        net = i < goal
        x = dict.fromkeys(cols, '')
        x.update(
            project=g,
            case_id='fixture' + str(i),
            channel='optin' if i % 2 else 'partner',
            quote_day='1',
            quote_local=str(pr),
            activation_day='2' if net else '',
            settled_day='3' if net else '',
            received_local=str(pr if net else 0),
            refunded_local='0',
            fee_local='1' if net else '0',
            direct_cost_local='0',
            delivery_min=str(mins if net else 0),
            support_min='0',
            accepted_day='3' if net else '',
            second_day='9' if net else '',
            second_kind='change'
            if g == 'CERT' and net
            else ('new' if i == 0 else 'replay')
            if net
            else 'none',
            action_verified=str(int(net)),
            incident='0',
            open_risk='0',
        )
        rows.append(x)
    cost = [
        dict(project=g, day='1', category='acq', channel=k, minutes='60', cash_local='0')
        for k in ['partner', 'optin']
    ]
    return rows, cost


def bad(rows, c):
    try:
        analyze('SKU', rows, c)
    except (ValueError, decimal.InvalidOperation):
        return True
    return False


check(all(t['decision'].startswith('未启动') for t in evaluate(root)), 'originals')
for g in gates:
    r, c = make(g)
    d = analyze(g, r, c)
    check(d['decision'].startswith('数字门槛'), g)
    check(len(d['by_channel']) == 2 and d['accepted_unreversed'] == gates[g][2], g + ' channels')
    check(analyze(g, r[:-1], c)['decision'].startswith('报价分母不足'), g + ' N')
    q = analyze(g, r, c[:1])
    check(q['decision'].startswith('未填全') and q['per_net_gbp'] == None, g + ' missing acq')
    r[0]['open_risk'] = '1'
    q = analyze(g, r, c)
    check(q['accepted_unreversed'] == gates[g][2] - 1 and q['decision'].startswith('未决'), g + ' unresolved')
    r[0]['incident'] = '1'
    check('红线' in analyze(g, r, c)['decision'], g + ' incident')
    r, c = make(g)
    c[0]['cash_local'] = str(gates[g][4] + 1)
    check('红线' in analyze(g, r, c)['decision'], g + ' ceiling')
    r, c = make(g)
    c[0]['minutes'] = '721'
    check('红线' in analyze(g, r, c)['decision'], g + ' time')
    r, c = make(g)
    r[0]['refunded_local'] = '1'
    q = analyze(g, r, c)
    check(q['accepted_unreversed'] == gates[g][2] - 1 and not q['decision'].startswith('数字'), g + ' refund')
    r, c = make(g)
    r[0]['second_kind'] = 'replay' if g != 'CERT' else 'change'
    r[0]['second_day'] = '8'
    check(not analyze(g, r, c)['decision'].startswith('数字'), g + ' short or replay')
r, c = make('SKU')
for i in range(3):
    r[i].update(
        activation_day='',
        settled_day='',
        received_local='0',
        delivery_min='0',
        accepted_day='',
        second_day='',
        second_kind='none',
        action_verified='0',
        fee_local='0',
    )
o = analyze('SKU', r, c)
check(
    o['cac_per_net_gbp'] == None
    and o['decision'].startswith('停止')
    and o['cohort_contribution_gbp'] == '-40.00',
    'zero',
)
for k, fail in [
    ('case_id', ' FIXTURE1'),
    ('channel', 'test'),
    ('delivery_min', ''),
    ('delivery_min', '-5'),
    ('quote_day', '0'),
    ('settled_day', ''),
    ('received_local', '31'),
    ('second_day', '2'),
    ('refunded_local', '60'),
    ('fee_local', 'Infinity'),
    ('second_kind', 'change'),
]:
    r, c = make('SKU')
    r[0][k] = fail
    check(bad(r, c), k)
r, c = make('SKU')
check(bad(r + r[:1], c), 'overflow')
c.append(dict(project='SKU', day='2', category='acq', channel='other', minutes='12', cash_local='1'))
d = analyze('SKU', r, c)
check(
    d['total_cac_outlay_gbp'] == '45.00'
    and d['by_channel']['other']['total_contribution_gbp'] == '-5.00'
    and d['by_channel']['other']['net_cac_gbp'] == None,
    'failed channel',
)
check(d['cohort_contribution_gbp'] == '84.00', 'labour')
r, c = make('SKU')
r[0]['action_verified'] = '0'
r[1]['action_verified'] = '0'
check(not analyze('SKU', r, c)['decision'].startswith('数字'), 'no action')
r, c = make('SKU')
c[0].update(minutes='148', cash_local='6')
check(not analyze('SKU', r, c)['decision'].startswith('数字'), 'CAC')
r, c = make('SKU')
c[0].update(minutes='147', cash_local='6')
check(analyze('SKU', r, c)['decision'].startswith('数字'), 'CAC exact')
print(n, 'synthetic formula and gate cases passed. No user data.')
