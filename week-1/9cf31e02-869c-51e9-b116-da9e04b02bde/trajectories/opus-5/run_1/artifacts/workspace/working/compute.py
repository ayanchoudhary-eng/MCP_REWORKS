from fractions import Fraction
from decimal import Decimal, ROUND_HALF_UP
from datetime import datetime, timezone, timedelta
import csv, json, collections

PERIOD_START = datetime(2026, 10, 1, 7, 0, tzinfo=timezone.utc)   # 2026-10-01 00:00 -07:00
PERIOD_END   = datetime(2026, 11, 1, 7, 0, tzinfo=timezone.utc)   # 2026-11-01 00:00 -07:00

def ts(s):
    return datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)

# GPU tag register (live Airtable, tblOrrGpuTagReg): resource -> [(effective_from, team)]
TAGS = collections.defaultdict(list)
for res, team, eff in [
    ("gpu-a100-01", "ads-ranking",        "2025-01-01T00:00:00Z"),
    ("gpu-a100-02", "ads-ranking",        "2025-01-01T00:00:00Z"),
    ("gpu-a100-02", "recsys",             "2026-10-15T00:00:00Z"),
    ("gpu-a100-03", "catalog-ml",         "2025-01-01T00:00:00Z"),
    ("gpu-a100-04", "checkout-fraud",     "2025-01-01T00:00:00Z"),
    ("gpu-a100-05", "data-platform",      "2025-01-01T00:00:00Z"),
    ("gpu-a100-05", "ml-infra",           "2026-11-01T09:00:00Z"),
    ("gpu-a100-06", "data-platform",      "2025-01-01T00:00:00Z"),
    ("gpu-a100-06", "forecasting",        "2026-10-08T12:00:00Z"),
    ("gpu-a100-07", "forecasting",        "2025-01-01T00:00:00Z"),
    ("gpu-a100-08", "genai-assist",       "2025-01-01T00:00:00Z"),
    ("gpu-a100-09", "genai-assist",       "2025-01-01T00:00:00Z"),
    ("gpu-a100-09", "ml-infra",           "2026-11-01T09:00:00Z"),
    ("gpu-a100-10", "growth-experiments", "2025-01-01T00:00:00Z"),
    ("gpu-a100-11", "identity-risk",      "2025-01-01T00:00:00Z"),
    ("gpu-a100-12", "maps-routing",       "2025-01-01T00:00:00Z"),
    ("gpu-h100-13", "platform-overhead",  "2025-01-01T00:00:00Z"),
    ("gpu-h100-14", "recsys",             "2025-01-01T00:00:00Z"),
    ("gpu-h100-15", "recsys",             "2025-01-01T00:00:00Z"),
    ("gpu-h100-15", "search-relevance",   "2026-10-20T00:00:00Z"),
    ("gpu-h100-16", "search-relevance",   "2025-01-01T00:00:00Z"),
    ("gpu-h100-17", "speech",             "2025-01-01T00:00:00Z"),
    ("gpu-h100-18", "support-bots",       "2025-01-01T00:00:00Z"),
    ("gpu-h100-19", "trust-safety",       "2025-01-01T00:00:00Z"),
    ("gpu-h100-20", "vision-qa",          "2025-01-01T00:00:00Z"),
    ("gpu-h100-21", "warehouse-robotics", "2025-01-01T00:00:00Z"),
    ("gpu-h100-22", "genai-assist",       "2025-01-01T00:00:00Z"),
    ("gpu-h100-22", "trust-safety",       "2026-10-25T06:00:00Z"),
    ("gpu-h100-23", "catalog-ml",         "2025-01-01T00:00:00Z"),
    ("gpu-h100-24", "ads-ranking",        "2025-01-01T00:00:00Z"),
    ("gpu-l4-25",   "support-bots",       "2025-01-01T00:00:00Z"),
    ("gpu-l4-26",   "identity-risk",      "2025-01-01T00:00:00Z"),
    ("gpu-l4-26",   "checkout-fraud",     "2026-10-03T00:00:00Z"),
    ("gpu-l4-27",   "maps-routing",       "2025-01-01T00:00:00Z"),
    ("gpu-l4-28",   "vision-qa",          "2025-01-01T00:00:00Z"),
    ("gpu-l4-29",   "forecasting",        "2025-01-01T00:00:00Z"),
    ("gpu-l4-30",   "search-relevance",   "2025-01-01T00:00:00Z"),
]:
    TAGS[res].append((ts(eff), team))
for v in TAGS.values():
    v.sort()

# Cluster namespaces (live Airtable, tblOrrNamespace): namespace -> team label
NS = {
    "ml-ads": "ads-ranking",
    "ml-forecast": "forecasting",
    "ml-scratch": "platform-overhead",
    "ml-vision": "vision-qa",
    "ml-recsys-old": "recsys",
}

def attribute(res, ns, start):
    if res == "pool-h100-shared":
        return NS[ns]
    rows = [(e, t) for (e, t) in TAGS[res] if e <= start]
    return rows[-1][1]

rows = list(csv.DictReader(open("/workspace/records.csv")))

# One record per job: dedupe by job id, keeping the first occurrence.
seen, recs, dropped = set(), [], []
for r in rows:
    start = ts(r["started_at"])
    if not (PERIOD_START <= start < PERIOD_END):
        continue
    if r["job"] in seen:
        dropped.append((r["usage_id"], r["job"]))
        continue
    seen.add(r["job"])
    recs.append((r["usage_id"], r["resource"], r["namespace"], start,
                 Fraction(r["gpu_hours"]), r["job"]))

print("records in period (deduped):", len(recs))
print("duplicate job records dropped:", len(dropped), dropped)

hours = collections.defaultdict(Fraction)
for uid, res, ns, start, h, job in recs:
    hours[attribute(res, ns, start)] += h

total = sum(hours.values())
print("total org GPU-hours:", float(total))

# Rate card RC-2026-10 reissue 2 (approved, effective 2026-10-01), marginal tiers
def price(H):
    amt = Fraction(0)
    amt += min(H, Fraction(2000)) * Fraction("2.4000")
    if H > 2000:
        amt += (min(H, Fraction(5000)) - 2000) * Fraction("2.0500")
    if H > 5000:
        amt += (H - 5000) * Fraction("1.8500")
    return amt

gross = price(total)
invoice_cents = int(Decimal(gross.numerator) / Decimal(gross.denominator)
                    * 100).__class__  # placeholder
inv = (Decimal(gross.numerator) / Decimal(gross.denominator)).quantize(
    Decimal("0.01"), rounding=ROUND_HALF_UP)
print("org invoice (exact):", float(gross), "-> rounded:", inv)
INVOICE_CENTS = int(inv * 100)

# Rule 5: teams under 60.00 hours fold into platform-overhead before the split
raw_hours = dict(hours)
THRESHOLD = Fraction(60)
small = sorted(t for t, h in hours.items() if h < THRESHOLD and t != "platform-overhead")
charge_hours = {t: h for t, h in hours.items() if t == "platform-overhead" or h >= THRESHOLD}
charge_hours.setdefault("platform-overhead", Fraction(0))
for t in small:
    charge_hours["platform-overhead"] += hours[t]
print("small teams folded:", [(t, float(hours[t])) for t in small])

# Rule 6: largest remainder
shares = {t: Fraction(INVOICE_CENTS) * h / total for t, h in charge_hours.items()}
cents = {t: int(s) for t, s in shares.items()}
rem = INVOICE_CENTS - sum(cents.values())
order = sorted(shares, key=lambda t: (-(shares[t] - int(shares[t])), t))
for t in order[:rem]:
    cents[t] += 1
print("after split:", dict(sorted(cents.items())), "sum:", sum(cents.values()))

# Rule 7: signed allocation exception caps; excess to platform-overhead
CAPS = {"support-bots": 64000, "forecasting": 110000}
for t, cap in CAPS.items():
    if cents.get(t, 0) > cap:
        excess = cents[t] - cap
        cents[t] = cap
        cents["platform-overhead"] += excess
        print(f"cap {t}: excess {excess} -> platform-overhead")

print()
print("FINAL (ascending team name):")
for t in sorted(cents):
    print(f"  {t:20s} {cents[t]:>8d}  (hours {float(charge_hours[t]):.2f})")
print("sum of posted cents:", sum(cents.values()), "vs invoice", INVOICE_CENTS)

json.dump({"invoice_cents": INVOICE_CENTS,
           "total_hours": str(total),
           "raw_hours": {t: str(h) for t, h in raw_hours.items()},
           "charge_hours": {t: str(h) for t, h in charge_hours.items()},
           "cents": cents, "small": small},
          open("/workspace/result.json", "w"), indent=2)
