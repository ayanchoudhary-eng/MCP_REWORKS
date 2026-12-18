"""Restate the Q3 2026 campaign ledger under AS-2026 edition 2.

Records used (AS-2026 s1.3):
  orders/refunds   - payment system (Stripe, live; 9 Oct export verified against it)
  touches          - event stream (Segment, live; 9 Oct exports verified against it)
  Mailchimp status - Mailchimp (live: two unsubscribes recorded after the 1 Jul export)
  Klaviyo profiles - Klaviyo (live; 9 Oct export verified against it)
  lawful basis     - HubSpot (live; the 1 Aug export predates one withdrawal)
  map/adj/owners   - attribution base (live)
"""
import csv, json, datetime as dt
from decimal import Decimal, ROUND_HALF_UP

D = Decimal
DATA = '/workspace/data/'


def ts(s):
    return dt.datetime.strptime(s.replace('Z', ''), '%Y-%m-%dT%H:%M:%S')


def epoch(n):
    return dt.datetime(1970, 1, 1) + dt.timedelta(seconds=n)


def q2(x):
    return x.quantize(D('0.01'), rounding=ROUND_HALF_UP)


# Q3 2026 in UK local time (BST = UTC+1 throughout Jul-Sep 2026), expressed in UTC
Q3_FROM = ts('2026-06-30T23:00:00')
Q3_TO = ts('2026-09-30T23:00:00')          # exclusive
CUTOFF = ts('2026-10-14T22:59:00')          # 23:59 UK on 14 Oct, inclusive

# ---------------------------------------------------------------- ledger lines
LINES = {}
for r in csv.DictReader(open(DATA + 'campaign-ledger-working-q3-2026.csv')):
    LINES[r['line']] = {
        'line': r['line'], 'channel': r['channel'], 'campaign': r['campaign'],
        'print_page': r['print_page'],
        'keyed_orders': D(r['attributed_orders']),
        'keyed_revenue': D(r['attributed_revenue_gbp']),
        'keyed_owner': r['budget_owner'],
    }

LOOKBACK = {'Email': 7, 'Paid social': 28, 'Paid search': 30,
            'Affiliates': 30, 'Partnerships': 30, 'Organic social': 7}

OWNERS = {  # Channel owners table in the base, as it stands at close
    'Email': 'priya.raman@saltmarsh-outfitters.invalid',
    'Paid social': 'tom.ashby@saltmarsh-outfitters.invalid',
    'Paid search': 'owen.lacey@saltmarsh-outfitters.invalid',
    'Affiliates': 'rhiannon.vos@saltmarsh-outfitters.invalid',
    'Partnerships': 'elin.morgan@saltmarsh-outfitters.invalid',
    'Organic social': 'beca.tremayne@saltmarsh-outfitters.invalid',
}

# ------------------------------------------------------------------- UTM map
# Base rows, in force as the run closes (s7.1/s7.4): latest Map row per
# source+campaign, less any Void row naming it.
utm_rows, utm_voids = [], set()
for r in csv.DictReader(open(DATA + 'utm-map-export-2026-10-09.csv')):
    key = (r['source'], r['campaign'])
    if r['entry'] == 'Void':
        utm_voids.add(key)
    else:
        utm_rows.append((ts(r['entered_utc']), key, r['line']))
UTM = {}
for entered, key, line in sorted(utm_rows):
    UTM[key] = line
for key in utm_voids:
    UTM.pop(key, None)
UTM = {k: v for k, v in UTM.items() if v}

# --------------------------------------------------------- order adjustments
# Exclude SMO-40744 (8 Oct) voided on 10 Oct -> no exclusion stands at close.
EXCLUDED = set()

# ------------------------------------------------------------------- orders
REFUND_CREATED = {           # payment system, live
    'SMO-40336': epoch(1784455320),
    'SMO-40731': epoch(1787414400),
    'SMO-40284': epoch(1787821920),
    'SMO-40618': epoch(1789136400),
    'SMO-40138': epoch(1791819000),   # created after the 9 Oct export, before cut-off
    'SMO-40697': epoch(1792146600),   # created after the 14 Oct cut-off
}
REFUND_AMOUNT = {            # payment system, live
    'SMO-40336': D('89.00'), 'SMO-40731': D('189.00'), 'SMO-40284': D('5.40'),
    'SMO-40618': D('68.00'), 'SMO-40138': D('52.00'), 'SMO-40697': D('249.00'),
}

orders = {}
for r in csv.DictReader(open(DATA + 'stripe-orders-export-2026-10-09.csv')):
    oid = r['order_id']
    paid = D(r['amount_paid_gbp'].replace(',', ''))
    netted = D('0.00')
    if oid in REFUND_AMOUNT and REFUND_CREATED[oid] <= CUTOFF:
        netted = REFUND_AMOUNT[oid]
    orders[oid] = {
        'order': oid, 'placed': ts(r['created_utc']), 'email': r['customer_email'],
        'channel': r['sales_channel'], 'paid': paid, 'netted': netted,
        'refund_total': REFUND_AMOUNT.get(oid, D('0.00')),
    }


def is_conversion(o):
    if o['channel'] != 'web':
        return False, 'wholesale order, for information only (s2.1)'
    if not (Q3_FROM <= o['placed'] < Q3_TO):
        return False, 'placed outside Q3 2026 UK time (s2.2)'
    if o['email'].endswith('@saltmarsh-outfitters.invalid'):
        return False, 'staff account order (s2.3)'
    if o['order'] in EXCLUDED:
        return False, 'excluded in Order adjustments (s2.3/s7.2)'
    if o['netted'] >= o['paid']:
        return False, 'refunded in full by the cut-off (s3.3)'
    return True, ''


CONVERSIONS = {k: v for k, v in orders.items() if is_conversion(v)[0]}
for o in CONVERSIONS.values():
    o['revenue'] = q2((o['paid'] - o['netted']) / D('1.20'))

# ------------------------------------------------------------------ contacts
anon2email = {r['anonymous_id']: r['email']
              for r in csv.DictReader(open(DATA + 'segment-identity-export-2026-10-09.csv'))}
klaviyo = {r['profile_id']: r['email']
           for r in csv.DictReader(open(DATA + 'klaviyo-profiles-export-2026-10-09.csv'))}

# Mailchimp audience, live.  The 1 Jul export is stale: two members unsubscribed
# on 2 and 3 Jul.  Mailchimp is the record (s1.3, s4.4).
mc = {}
for r in csv.DictReader(open(DATA + 'mailchimp-audience-export-2026-07-01.csv')):
    mc[r['subscriber_hash']] = {'email': r['email'], 'status': r['status'],
                                'last_changed': ts(r['last_changed'])}
MC_LIVE = {
    'd1bb655df544df7a96882712d7d55271': ('unsubscribed', '2026-07-02T08:14:00Z'),
    'd22b43f988586e7a3a7fcd056ff9c7af': ('unsubscribed', '2026-07-03T08:15:00Z'),
    'b5f61fbdef7e09958c1cf54174af1fed': ('cleaned', '2026-06-12T07:00:00Z'),
}
for h, (status, changed) in MC_LIVE.items():
    mc[h]['status'] = status
    mc[h]['last_changed'] = ts(changed)

# CRM, live.  Every Saltmarsh contact holds Consent except these two.
CRM_EXCEPTIONS = {
    'kerensa.nankivell@outlook.invalid': (None, None),              # no basis recorded
    'rhys.keast@gmail.invalid': ('Withdrawn', dt.datetime(2026, 8, 20)),
}
CRM_EMAILS = set()
for r in csv.DictReader(open(DATA + 'hubspot-consent-export-2026-08-01.csv')):
    CRM_EMAILS.add(r['email'])
CRM_EMAILS |= {o['email'] for o in orders.values()}
CRM_EMAILS |= set(anon2email.values()) | set(klaviyo.values()) | {m['email'] for m in mc.values()}


def basis_ok(email, when):
    if email in CRM_EXCEPTIONS:
        basis, withdrawn = CRM_EXCEPTIONS[email]
        if basis is None:
            return False, 'no lawful basis recorded in the CRM (s4.3)'
        if basis == 'Withdrawn' and when >= withdrawn:
            return False, 'basis Withdrawn on %s (s4.3)' % withdrawn.date()
    return True, ''


# ------------------------------------------------------------------- touches
touches = []
for r in csv.DictReader(open(DATA + 'segment-touch-export-2026-10-09.csv')):
    when = ts(r['timestamp_utc'])
    src, camp, uid = r['utm_source'], r['utm_campaign'], r['user_id']
    rec = {'event_id': r['event_id'], 'when': when, 'source': src,
           'medium': r['utm_medium'], 'campaign': camp,
           'system': r['source_system'], 'user_id': uid, 'drop': None}

    if r['source_system'] == 'mailchimp':
        m = mc.get(uid)
        rec['email'] = m['email'] if m else None
        if m and m['status'] != 'subscribed' and when >= m['last_changed']:
            rec['drop'] = 'Mailchimp member %s on %s; click does not count (s4.4)' % (
                m['status'], m['last_changed'].strftime('%Y-%m-%d %H:%M'))
    elif r['source_system'] == 'klaviyo':
        rec['email'] = klaviyo.get(uid)
    else:
        rec['email'] = anon2email.get(uid)

    if rec['email'] is None:
        rec['drop'] = rec['drop'] or 'touch belongs to no identified contact (s4.2)'
    else:
        ok, why = basis_ok(rec['email'], when)
        if not ok:
            rec['drop'] = rec['drop'] or why

    rec['line'] = UTM.get((src, camp))
    if rec['line'] is None:
        rec['drop'] = rec['drop'] or (
            'source/campaign %s / %s has no line in the UTM map at close (s4.5)' % (src, camp))
    touches.append(rec)

by_contact = {}
for t in touches:
    if t['email']:
        by_contact.setdefault(t['email'], []).append(t)
for v in by_contact.values():
    v.sort(key=lambda t: t['when'])

# --------------------------------------------------------------- touch paths
results = {k: {'orders': D(0), 'revenue': D(0)} for k in LINES}
detail = []

for oid, o in sorted(CONVERSIONS.items(), key=lambda kv: kv[1]['placed']):
    cand = [t for t in by_contact.get(o['email'], [])
            if t['when'] < o['placed'] and not t['drop']]
    earliest = {}
    for t in cand:                       # s5.1 - a line reaches a contact once
        earliest.setdefault(t['line'], t)
    path, rejected = [], []
    for line, t in earliest.items():
        days = (o['placed'] - t['when']).total_seconds() / 86400.0
        if days <= LOOKBACK[LINES[line]['channel']]:
            path.append(t)
        else:
            rejected.append((t, days))
    path.sort(key=lambda t: t['when'])

    n = len(path)
    if n == 0:
        shares = []
    elif n == 1:
        shares = [D(1)]
    elif n == 2:
        shares = [D('0.5'), D('0.5')]
    else:
        mid = (D('0.2') / D(n - 2))
        shares = [D('0.4')] + [mid] * (n - 2) + [D('0.4')]

    for t, s in zip(path, shares):
        results[t['line']]['orders'] += s
        results[t['line']]['revenue'] += s * o['revenue']
    if n == 0:
        results['ATT-Q3-16']['orders'] += D(1)
        results['ATT-Q3-16']['revenue'] += o['revenue']

    detail.append({'order': oid, 'o': o, 'path': path, 'shares': shares,
                   'rejected': rejected,
                   'dropped': [t for t in by_contact.get(o['email'], [])
                               if t['when'] < o['placed'] and t['drop']]})

for k, v in results.items():
    v['orders'] = q2(v['orders'])
    v['revenue'] = q2(v['revenue'])

# ------------------------------------------------------------ state the lines
out = []
for k, L in LINES.items():
    r = dict(L)
    if k == 'ATT-Q3-17':                                     # s8.2
        r['status'] = 'Merged'
        r['orders'] = D('0.00')
        r['revenue'] = D('0.00')
    else:
        r['orders'] = results[k]['orders']
        r['revenue'] = results[k]['revenue']
        within = abs(r['revenue'] - L['keyed_revenue']) <= D('5.00')
        r['status'] = 'Confirmed' if within else 'Restated'
        if within:
            r['orders'] = L['keyed_orders']
            r['revenue'] = L['keyed_revenue']
    r['owner'] = '' if L['channel'] == 'Direct' else OWNERS[L['channel']]
    r['computed_revenue'] = results[k]['revenue']
    r['computed_orders'] = results[k]['orders']
    out.append(r)

json.dump({'lines': [{kk: str(vv) for kk, vv in r.items()} for r in out]},
          open('/workspace/work/lines.json', 'w'), indent=1)

attrib = sum(r['revenue'] for r in out if r['channel'] != 'Direct')
attrib_orders = sum(r['orders'] for r in out if r['channel'] != 'Direct')
direct = next(r['revenue'] for r in out if r['channel'] == 'Direct')

print('%-11s %-15s %-9s %-9s %-9s %-9s %s' %
      ('line', 'channel', 'keyedrev', 'calcrev', 'rev', 'orders', 'status'))
for r in out:
    print('%-11s %-15s %9s %9s %9s %9s %s' %
          (r['line'], r['channel'], r['keyed_revenue'], r['computed_revenue'],
           r['revenue'], r['orders'], r['status']))
print()
print('attributed revenue', attrib, 'orders', attrib_orders)
print('direct revenue', direct)
print('keyed total (non-direct)', sum(r['keyed_revenue'] for r in out if r['channel'] != 'Direct'))
for ch in LOOKBACK:
    print(ch, sum(r['revenue'] for r in out if r['channel'] == ch))
print('conversions', len(CONVERSIONS))
print('non-conversions:')
for k, o in sorted(orders.items()):
    ok, why = is_conversion(o)
    if not ok and Q3_FROM <= o['placed'] < Q3_TO:
        print('  ', k, o['placed'], o['channel'], o['paid'], why)

print('\n================ per-order detail ================')
for d in detail:
    o = d['o']
    print('%s  placed %s  paid %s net %s rev %s' % (
        d['order'], o['placed'], o['paid'], o['netted'], o['revenue']))
    for t, s in zip(d['path'], d['shares']):
        print('     + %s %s/%s %s  share %s -> %s' % (
            t['when'], t['source'], t['campaign'], t['line'], s, q2(s * o['revenue'])))
    for t, days in d['rejected']:
        print('     - %s %s/%s %s  outside lookback (%.1f d)' % (
            t['when'], t['source'], t['campaign'], t['line'], days))
    for t in d['dropped']:
        print('     x %s %s/%s  %s' % (t['when'], t['source'], t['campaign'], t['drop']))
    if not d['path']:
        print('     = Direct / unattributed (s5.3)')


# ------------------------------------------------------------------ dump
import collections
per_line = collections.defaultdict(list)
for d in detail:
    o = d['o']
    for t, s in zip(d['path'], d['shares']):
        per_line[t['line']].append({
            'order': d['order'], 'placed': o['placed'].isoformat(),
            'paid': str(o['paid']), 'netted': str(o['netted']),
            'revenue': str(o['revenue']), 'share': str(s),
            'credit': str(q2(s * o['revenue'])), 'touch': t['when'].isoformat(),
            'source': t['source'], 'campaign': t['campaign'], 'medium': t['medium'],
            'path': [tt['line'] for tt in d['path']],
        })
    if not d['path']:
        per_line['ATT-Q3-16'].append({
            'order': d['order'], 'placed': o['placed'].isoformat(),
            'paid': str(o['paid']), 'netted': str(o['netted']),
            'revenue': str(o['revenue']), 'share': '1', 'credit': str(o['revenue']),
            'touch': '', 'source': '', 'campaign': '', 'medium': '', 'path': [],
        })

events = []
for d in detail:
    for t, days in d['rejected']:
        events.append({'kind': 'lookback', 'order': d['order'], 'line': t['line'],
                       'touch': t['when'].isoformat(), 'source': t['source'],
                       'campaign': t['campaign'], 'days': round(days, 2),
                       'placed': d['o']['placed'].isoformat()})
    for t in d['dropped']:
        events.append({'kind': 'dropped', 'order': d['order'],
                       'line': t['line'] or '', 'touch': t['when'].isoformat(),
                       'source': t['source'], 'campaign': t['campaign'],
                       'why': t['drop'], 'placed': d['o']['placed'].isoformat()})

noncon = []
for k, o in sorted(orders.items()):
    ok, why = is_conversion(o)
    if not ok:
        noncon.append({'order': k, 'placed': o['placed'].isoformat(),
                       'paid': str(o['paid']), 'sales': o['channel'],
                       'email': o['email'], 'why': why,
                       'refund': str(o['refund_total'])})

json.dump({
    'lines': [{kk: str(vv) for kk, vv in r.items()} for r in out],
    'per_line': per_line, 'events': events, 'noncon': noncon,
    'attributed_revenue': str(attrib), 'attributed_orders': str(attrib_orders),
    'direct_revenue': str(direct),
    'channel_revenue': {ch: str(sum(r['revenue'] for r in out if r['channel'] == ch))
                        for ch in LOOKBACK},
    'channel_orders': {ch: str(sum(r['orders'] for r in out if r['channel'] == ch))
                       for ch in LOOKBACK},
    'conversions': len(CONVERSIONS),
    'order_revenue': {k: str(v['revenue']) for k, v in CONVERSIONS.items()},
}, open('/workspace/work/pack.json', 'w'), indent=1)
print('dumped')
