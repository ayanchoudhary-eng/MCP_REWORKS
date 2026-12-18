"""Stage the move from Jago's keyed total to the restated attributed revenue.

Each stage switches on one more AS-2026 edition 2 rule, starting from the legacy
tool's edition 1 settings, so the bridge adds up.
"""
import csv, datetime as dt
from decimal import Decimal, ROUND_HALF_UP

D = Decimal
DATA = '/workspace/data/'


def ts(s):
    return dt.datetime.strptime(s.replace('Z', ''), '%Y-%m-%dT%H:%M:%S')


def epoch(n):
    return dt.datetime(1970, 1, 1) + dt.timedelta(seconds=n)


def q2(x):
    return x.quantize(D('0.01'), rounding=ROUND_HALF_UP)


CUTOFF = ts('2026-10-14T22:59:00')
LOOKBACK = {'Email': 7, 'Paid social': 28, 'Paid search': 30, 'Affiliates': 30,
            'Partnerships': 30, 'Organic social': 7}
CHANNEL = {r['line']: r['channel']
           for r in csv.DictReader(open(DATA + 'campaign-ledger-working-q3-2026.csv'))}

REFUND = {'SMO-40336': (D('89.00'), epoch(1784455320)),
          'SMO-40731': (D('189.00'), epoch(1787414400)),
          'SMO-40284': (D('5.40'), epoch(1787821920)),
          'SMO-40618': (D('68.00'), epoch(1789136400)),
          'SMO-40138': (D('52.00'), epoch(1791819000)),
          'SMO-40697': (D('249.00'), epoch(1792146600))}

ORDERS = []
for r in csv.DictReader(open(DATA + 'stripe-orders-export-2026-10-09.csv')):
    ORDERS.append({'order': r['order_id'], 'placed': ts(r['created_utc']),
                   'email': r['customer_email'], 'sales': r['sales_channel'],
                   'paid': D(r['amount_paid_gbp'].replace(',', ''))})

anon2email = {r['anonymous_id']: r['email']
              for r in csv.DictReader(open(DATA + 'segment-identity-export-2026-10-09.csv'))}
klaviyo = {r['profile_id']: r['email']
           for r in csv.DictReader(open(DATA + 'klaviyo-profiles-export-2026-10-09.csv'))}
mc = {}
for r in csv.DictReader(open(DATA + 'mailchimp-audience-export-2026-07-01.csv')):
    mc[r['subscriber_hash']] = {'email': r['email'], 'status': r['status'],
                                'last_changed': ts(r['last_changed'])}
for h, (st, ch) in {'d1bb655df544df7a96882712d7d55271': ('unsubscribed', '2026-07-02T08:14:00Z'),
                    'd22b43f988586e7a3a7fcd056ff9c7af': ('unsubscribed', '2026-07-03T08:15:00Z'),
                    'b5f61fbdef7e09958c1cf54174af1fed': ('cleaned', '2026-06-12T07:00:00Z')}.items():
    mc[h]['status'], mc[h]['last_changed'] = st, ts(ch)
CRM = {'kerensa.nankivell@outlook.invalid': (None, None),
       'rhys.keast@gmail.invalid': ('Withdrawn', dt.datetime(2026, 8, 20))}

MAP_CLOSE = {}
voids = set()
rows = []
for r in csv.DictReader(open(DATA + 'utm-map-export-2026-10-09.csv')):
    k = (r['source'], r['campaign'])
    if r['entry'] == 'Void':
        voids.add(k)
    else:
        rows.append((ts(r['entered_utc']), k, r['line']))
for _, k, line in sorted(rows):
    MAP_CLOSE[k] = line
MAP_PRINT = {k: v for k, v in MAP_CLOSE.items() if v}          # as the legacy tool read it
MAP_CLOSE = {k: v for k, v in MAP_CLOSE.items() if v and k not in voids}

TOUCHES = []
for r in csv.DictReader(open(DATA + 'segment-touch-export-2026-10-09.csv')):
    TOUCHES.append({'when': ts(r['timestamp_utc']), 'source': r['utm_source'],
                    'campaign': r['utm_campaign'], 'system': r['source_system'],
                    'uid': r['user_id']})


def contact(t):
    if t['system'] == 'mailchimp':
        m = mc.get(t['uid'])
        return m['email'] if m else None
    if t['system'] == 'klaviyo':
        return klaviyo.get(t['uid'])
    return anon2email.get(t['uid'])


for t in TOUCHES:
    t['email'] = contact(t)


def run(uk_dates, net_refunds, close_base, check_basis, per_channel_lookback, position):
    if uk_dates:
        lo, hi = ts('2026-06-30T23:00:00'), ts('2026-09-30T23:00:00')
    else:
        lo, hi = ts('2026-07-01T00:00:00'), ts('2026-10-01T00:00:00')
    utm = MAP_CLOSE if close_base else MAP_PRINT
    excluded = set() if close_base else {'SMO-40744'}

    convs = []
    for o in ORDERS:
        if o['sales'] != 'web' or not (lo <= o['placed'] < hi):
            continue
        if o['email'].endswith('@saltmarsh-outfitters.invalid') or o['order'] in excluded:
            continue
        netted = D('0.00')
        if net_refunds and o['order'] in REFUND and REFUND[o['order']][1] <= CUTOFF:
            netted = REFUND[o['order']][0]
        if net_refunds and netted >= o['paid']:
            continue
        convs.append(dict(o, revenue=q2((o['paid'] - netted) / D('1.20'))))

    by = {}
    for t in TOUCHES:
        if t['email']:
            by.setdefault(t['email'], []).append(t)
    for v in by.values():
        v.sort(key=lambda t: t['when'])

    total = D(0)
    for o in convs:
        cand = []
        for t in by.get(o['email'], []):
            if t['when'] >= o['placed']:
                continue
            line = utm.get((t['source'], t['campaign']))
            if not line:
                continue
            if check_basis:
                if t['system'] == 'mailchimp':
                    m = mc[t['uid']]
                    if m['status'] != 'subscribed' and t['when'] >= m['last_changed']:
                        continue
                basis, wd = CRM.get(t['email'], ('Consent', None))
                if basis is None or (basis == 'Withdrawn' and t['when'] >= wd):
                    continue
            cand.append((t, line))

        if position:
            earliest = {}
            for t, line in cand:
                earliest.setdefault(line, t)
            path = []
            for line, t in earliest.items():
                lb = LOOKBACK[CHANNEL[line]] if per_channel_lookback else 30
                if (o['placed'] - t['when']).total_seconds() / 86400.0 <= lb:
                    path.append((t, line))
            path.sort(key=lambda p: p[0]['when'])
            n = len(path)
            if n == 1:
                shares = [D(1)]
            elif n == 2:
                shares = [D('0.5')] * 2
            elif n >= 3:
                shares = [D('0.4')] + [D('0.2') / D(n - 2)] * (n - 2) + [D('0.4')]
            else:
                shares = []
            for (t, line), s in zip(path, shares):
                total += s * o['revenue']
        else:                                   # edition 1: last non-direct click
            within = [(t, line) for t, line in cand
                      if (o['placed'] - t['when']).total_seconds() / 86400.0
                      <= (LOOKBACK[CHANNEL[line]] if per_channel_lookback else 30)]
            if within:
                total += o['revenue']
    return q2(total)


stages = [
    ('Legacy print, edition 1 settings (one heading per campaign)',
     dict(uk_dates=False, net_refunds=False, close_base=False, check_basis=False,
          per_channel_lookback=False, position=False)),
    ('s2.2  quarter dated in UK local time',
     dict(uk_dates=True, net_refunds=False, close_base=False, check_basis=False,
          per_channel_lookback=False, position=False)),
    ('s3.1-3.3  refunds netted to the 14 Oct cut-off',
     dict(uk_dates=True, net_refunds=True, close_base=False, check_basis=False,
          per_channel_lookback=False, position=False)),
    ('s7.1-7.2  UTM map and order adjustments as they stand at close',
     dict(uk_dates=True, net_refunds=True, close_base=True, check_basis=False,
          per_channel_lookback=False, position=False)),
    ('s4.3-4.4  lawful basis in the CRM and audience status in the ESP',
     dict(uk_dates=True, net_refunds=True, close_base=True, check_basis=True,
          per_channel_lookback=False, position=False)),
    ('s5.2  each channel its own lookback',
     dict(uk_dates=True, net_refunds=True, close_base=True, check_basis=True,
          per_channel_lookback=True, position=False)),
    ('s5.1, s6.1  position-based credit replacing last non-direct click',
     dict(uk_dates=True, net_refunds=True, close_base=True, check_basis=True,
          per_channel_lookback=True, position=True)),
]

prev = None
print('%-62s %10s %10s' % ('stage', 'total', 'step'))
for label, kw in stages:
    t = run(**kw)
    print('%-62s %10s %10s' % (label, t, '' if prev is None else t - prev))
    prev = t
print('%-62s %10s %10s' % ('s8.1  Confirmed lines keep their keyed figures',
                           prev + D('4.50'), D('4.50')))
print()
print('keyed total ex Direct                 20162.22')
print('less the second-sender row, s8.2      -573.25  -> 19588.97')
