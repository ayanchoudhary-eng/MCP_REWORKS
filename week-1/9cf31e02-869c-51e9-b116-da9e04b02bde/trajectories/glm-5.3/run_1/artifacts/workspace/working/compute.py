"""October 2026 GPU chargeback computation (FIN-7731).

Period: usage-period event on the finance close calendar, 2026-10-01 00:00 to
2026-11-01 00:00 America/Los_Angeles (PDT, UTC-7 for the whole window).
"""
import csv
from collections import defaultdict
from datetime import datetime, timezone
from decimal import Decimal, ROUND_HALF_UP

W = '/workspace/working/'

# ---------- 1. records: one per job, inside the usage period ----------
PS = datetime(2026, 10, 1, 7, 0, tzinfo=timezone.utc)   # 2026-10-01 00:00 PDT
PE = datetime(2026, 11, 1, 7, 0, tzinfo=timezone.utc)   # 2026-11-01 00:00 PDT

def ts(s):
    return datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)

rows = list(csv.reader(open(W + 'usage.txt'), delimiter='|'))[1:]
seen, dropped = {}, []
for job, st, res, ns, hrs in rows:
    if job in seen:
        assert seen[job][:3] == (st, res, ns), (job, seen[job], (st, res, ns))
        dropped.append(job)
    else:
        seen[job] = (st, res, ns, Decimal(hrs))
print(f"records read {len(rows)}, unique jobs {len(seen)}, resent duplicates dropped {len(dropped)}: {sorted(set(dropped))}")

in_period = {j: v for j, v in seen.items() if PS <= ts(v[0]) < PE}
print(f"records in October usage period: {len(in_period)} (of {len(seen)})")

# ---------- 2. attribution ----------
tags = defaultdict(list)
for res, team, eff in list(csv.reader(open(W + 'tags.txt'), delimiter='|'))[1:]:
    tags[res].append((ts(eff), team))
for r in tags:
    tags[r].sort()

ns_team = {n: t for n, t, _ in list(csv.reader(open(W + 'namespaces.txt'), delimiter='|'))[1:]}

hours = defaultdict(lambda: Decimal('0'))
notes = []
for job, (st, res, ns, h) in in_period.items():
    dt = ts(st)
    if ns:
        team = ns_team[ns]
        assert team, (job, ns)
        basis = f'namespace {ns}'
    else:
        cand = [t for eff, t in tags[res] if eff <= dt]
        team = cand[-1]                     # latest tag row effective at or before start
        basis = f'tag on {res}'
    hours[team] += h
    notes.append((job, st, res, ns, team, basis, str(h)))

grand = sum(hours.values(), Decimal('0'))
print(f"\ndeduplicated period total: {grand} hours over {len(hours)} teams")
for t in sorted(hours):
    print(f"  {t:20s} {hours[t]}")

# ---------- 3. small teams (< 60.00) roll into platform-overhead ----------
THRESHOLD = Decimal('60.00')
charged, rolled, po_extra = {}, [], Decimal('0')
for t, h in hours.items():
    if h < THRESHOLD:
        rolled.append(t)
        po_extra += h
    else:
        charged[t] = h
charged['platform-overhead'] = charged.get('platform-overhead', Decimal('0')) + po_extra
print(f"\nrolled into platform-overhead (<{THRESHOLD}h): {rolled} = {po_extra} h")
print("charged teams and hours used for the split:")
total = sum(charged.values(), Decimal('0'))
for t in sorted(charged):
    print(f"  {t:20s} {charged[t]}")
print(f"  {'TOTAL':20s} {total}")

# ---------- 4. price on the rate card in force on 2026-10-01 ----------
# RC-2026-10 (reissue 2), approved, effective 2026-10-01; reissued 3 Nov 2026,
# replaces the 1 Oct card from the same effective date. Marginal tiers, USD/hour.
TIERS = [(Decimal('2000'), Decimal('2.4000')),
         (Decimal('5000'), Decimal('2.0500')),
         (None,       Decimal('1.8500'))]
remaining, cost, prev = total, Decimal('0'), Decimal('0')
for cap, rate in TIERS:
    if cap is None:
        cost += remaining * rate
        break
    span = min(remaining, cap - prev)
    if span <= 0:
        break
    cost += span * rate
    remaining -= span
    prev = cap
invoice = cost.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
invoice_cents = int(invoice * 100)
print(f"\nRC-2026-10 (reissue 2): raw cost {cost} -> invoice USD {invoice} ({invoice_cents} cents)")

# ---------- 5. largest-remainder split (in cents) ----------
shares = {t: Decimal(invoice_cents) * h / total for t, h in charged.items()}
whole = {t: int(s) for t, s in shares.items()}
leftover = invoice_cents - sum(whole.values())
by_rem = sorted(whole, key=lambda t: (-(shares[t] - whole[t]), t))
extra = {t: 0 for t in whole}
for t in by_rem[:leftover]:
    extra[t] = 1
split = {t: whole[t] + extra[t] for t in whole}
print(f"leftover cents: {leftover} -> {[t for t in by_rem[:leftover]]}")
print(f"sum of split: {sum(split.values())} (invoice cents {invoice_cents})")

# ---------- 6. signed exception caps ----------
# AX-2026-10-02 rev 2 (support-bots, USD 640, envelope completed 29 Sep 2026)
# AX-2026-10-09 (forecasting, USD 1,100, envelope completed 3 Nov 2026)
CAPS = {'support-bots': Decimal('640.00'), 'forecasting': Decimal('1100.00')}
final = dict(split)
for t, cap in CAPS.items():
    capc = int(cap * 100)
    if final[t] > capc:
        moved = final[t] - capc
        final[t] = capc
        final['platform-overhead'] += moved
        print(f"cap {t} at {capc}c, moved {moved}c to platform-overhead")
print(f"final sum: {sum(final.values())}")

# ---------- 7. write outputs ----------
with open(W + 'attribution.tsv', 'w', newline='') as f:
    w = csv.writer(f, delimiter='\t')
    w.writerow(['job', 'started_at', 'resource', 'namespace', 'team', 'basis', 'hours'])
    for row in sorted(notes, key=lambda r: r[1]):
        w.writerow(row)

with open(W + 'chargeback_plan.csv', 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['team', 'raw_hours', 'charged_hours', 'split_cents', 'final_cents'])
    for t in sorted(set(list(hours) + list(final))):
        w.writerow([t, f"{hours.get(t, Decimal('0')):.2f}",
                    f"{charged.get(t, Decimal('0')):.2f}",
                    split.get(t, ''), final.get(t, 0)])

print("\n=== FINAL (team: cents | dollars) ===")
for t in sorted(final):
    print(f"  {t:20s} {final[t]:>10d}  {final[t]/100:.2f}")
