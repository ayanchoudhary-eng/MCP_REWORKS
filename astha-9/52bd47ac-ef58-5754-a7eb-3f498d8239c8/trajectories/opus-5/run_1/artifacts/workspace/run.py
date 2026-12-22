"""PRS-2609 September 2026 partner redemption settlement computation.

Rules: PST-3 (data/partner_settlement_terms_PST-3.md) + PST-3 settlement notes (SETTLE ls-110).
Input snapshots are pasted from the base; recompute after any late register change.
"""
import json
from decimal import Decimal, ROUND_HALF_UP
from datetime import date

D = Decimal


def gbp(x):
    return x.quantize(D("0.01"), rounding=ROUND_HALF_UP)


def d(s):
    return date.fromisoformat(s)


# ---------------------------------------------------------------- registers
PARTNERS = [
    # (partner_id, status, recorded_at)
    ("PT-11", "active", "2026-01-05T09:00:00Z"),
    ("PT-12", "active", "2026-01-05T09:00:00Z"),
    ("PT-13", "active", "2026-01-05T09:00:00Z"),
    ("PT-14", "active", "2026-01-05T09:00:00Z"),
    ("PT-15", "active", "2026-01-05T09:00:00Z"),
    ("PT-16", "active", "2026-01-05T09:00:00Z"),
    ("PT-17", "active", "2026-01-05T09:00:00Z"),
    ("PT-18", "active", "2026-01-05T09:00:00Z"),
    ("PT-19", "active", "2025-02-01T09:00:00Z"),
    ("PT-19", "left", "2026-08-31T17:00:00Z"),
]

MEMBERS = [
    # (member_id, points_expire_on, recorded_at)
    ("LM-50101", "2027-01-01", "2026-03-01T09:00:00Z"),
    ("LM-50102", "2027-02-08", "2026-03-01T09:00:00Z"),
    ("LM-50103", "2026-09-23", "2026-03-01T09:00:00Z"),
    ("LM-50107", "2026-06-30", "2025-11-01T09:00:00Z"),
    ("LM-50104", "2027-04-22", "2026-03-01T09:00:00Z"),
    ("LM-50105", "2027-05-02", "2026-03-01T09:00:00Z"),
    ("LM-50106", "2027-06-09", "2026-03-01T09:00:00Z"),
    ("LM-50107", "2026-09-12", "2026-03-01T09:00:00Z"),
    ("LM-50108", "2027-08-23", "2026-03-01T09:00:00Z"),
    ("LM-50109", "2027-09-03", "2026-03-01T09:00:00Z"),
    ("LM-50110", "2026-09-05", "2026-03-01T09:00:00Z"),
    ("LM-50111", "2027-11-17", "2026-03-01T09:00:00Z"),
    ("LM-50112", "2027-12-24", "2026-03-01T09:00:00Z"),
    ("LM-50113", "2027-01-04", "2026-03-01T09:00:00Z"),
    ("LM-50114", "2026-09-19", "2026-03-01T09:00:00Z"),
    ("LM-50115", "2026-09-04", "2026-03-01T09:00:00Z"),
    ("LM-50116", "2027-04-25", "2026-03-01T09:00:00Z"),
    ("LM-50117", "2027-05-05", "2026-03-01T09:00:00Z"),
    ("LM-50118", "2026-09-14", "2026-03-01T09:00:00Z"),
    ("LM-50119", "2027-07-19", "2026-03-01T09:00:00Z"),
    ("LM-50120", "2027-08-26", "2026-03-01T09:00:00Z"),
    ("LM-50121", "2026-09-08", "2026-03-01T09:00:00Z"),
    ("LM-50122", "2027-10-13", "2026-03-01T09:00:00Z"),
    ("LM-50123", "2027-11-20", "2026-03-01T09:00:00Z"),
    ("LM-50124", "2026-09-02", "2026-03-01T09:00:00Z"),
    ("LM-50125", "2027-01-07", "2026-03-01T09:00:00Z"),
    ("LM-50126", "2026-09-16", "2026-03-01T09:00:00Z"),
    ("LM-50127", "2027-03-21", "2026-03-01T09:00:00Z"),
    ("LM-50128", "2027-04-01", "2026-03-01T09:00:00Z"),
    ("LM-50129", "2027-05-08", "2026-03-01T09:00:00Z"),
    ("LM-50130", "2027-06-15", "2026-03-01T09:00:00Z"),
    ("LM-50131", "2026-09-20", "2026-03-01T09:00:00Z"),
]

CARDS = [
    # (card_no, member_id, recorded_at)
    ("6280-1104-1379-1613", "LM-50101", "2026-02-01T09:00:00Z"),
    ("6280-1104-1758-2226", "LM-50102", "2026-02-01T09:00:00Z"),
    ("6280-1104-7713-0266", "LM-50103", "2026-02-01T09:00:00Z"),
    ("6280-1104-2137-2839", "LM-50104", "2026-02-01T09:00:00Z"),
    ("6280-1104-2516-3452", "LM-50105", "2026-02-01T09:00:00Z"),
    ("6280-1104-2895-4065", "LM-50106", "2026-02-01T09:00:00Z"),
    ("6280-1104-5521-0397", "LM-50107", "2026-02-01T09:00:00Z"),
    ("6280-1104-3274-4678", "LM-50108", "2026-02-01T09:00:00Z"),
    ("6280-1104-3653-5291", "LM-50109", "2026-02-01T09:00:00Z"),
    ("6280-1104-4032-5904", "LM-50110", "2026-02-01T09:00:00Z"),
    ("6280-1104-4411-6517", "LM-50111", "2026-02-01T09:00:00Z"),
    ("6280-1104-4790-7130", "LM-50112", "2026-02-01T09:00:00Z"),
    ("6280-1104-5169-7743", "LM-50113", "2026-02-01T09:00:00Z"),
    ("6280-1104-6638-1142", "LM-50114", "2026-02-01T09:00:00Z"),
    ("6280-1104-5548-8356", "LM-50115", "2026-02-01T09:00:00Z"),
    ("6280-1104-5927-8969", "LM-50116", "2026-02-01T09:00:00Z"),
    ("6280-1104-6306-9582", "LM-50117", "2026-02-01T09:00:00Z"),
    ("6280-1104-3307-9184", "LM-50118", "2026-02-01T09:00:00Z"),
    ("6280-1104-6685-1195", "LM-50119", "2026-02-01T09:00:00Z"),
    ("6280-1104-7064-1808", "LM-50120", "2026-02-01T09:00:00Z"),
    ("6280-1104-2290-7715", "LM-50121", "2026-02-01T09:00:00Z"),
    ("6280-1104-7443-2421", "LM-50122", "2026-02-01T09:00:00Z"),
    ("6280-1104-7822-3034", "LM-50123", "2026-02-01T09:00:00Z"),
    ("6280-1104-8201-3647", "LM-50124", "2026-02-01T09:00:00Z"),
    ("6280-1104-8580-4260", "LM-50125", "2026-02-01T09:00:00Z"),
    ("6280-1104-7731-0266", "LM-50126", "2026-02-01T09:00:00Z"),
    ("6280-1104-8959-4873", "LM-50127", "2026-02-01T09:00:00Z"),
    ("6280-1104-9338-5486", "LM-50128", "2026-02-01T09:00:00Z"),
    ("6280-1104-9717-6099", "LM-50129", "2026-02-01T09:00:00Z"),
    ("6280-1104-1096-6712", "LM-50130", "2026-02-01T09:00:00Z"),
    ("6280-1104-1475-7325", "LM-50131", "2026-02-01T09:00:00Z"),
    ("6280-1104-4410-5528", "LM-50126", "2026-07-14T09:00:00Z"),
    # corrected 2026-10-30: keyed to LM-50118 in error
    ("6280-1104-3307-9184", "LM-50131", "2026-10-30T10:20:00Z"),
]

# MSR issues that count under note N2: status Done and "Outcome: extension granted to <date>".
MSR_GRANTS = [
    ("MSR-411", "6280 1104 5521 0397", "2026-09-30"),
    ("MSR-415", "6280 1104 7731 0266", "2026-09-25"),
    ("MSR-416", "6280 1104 3307 9184", "2026-09-30"),
]

RATES = [
    # (partner_id, category, pence_per_point, effective_from, recorded_at)
    ("PT-11", "voucher", "0.50", "2026-07-01", "2026-06-28T09:00:00Z"),
    ("PT-12", "voucher", "0.55", "2026-07-01", "2026-06-28T09:00:00Z"),
    ("PT-13", "travel", "0.84", "2026-07-01", "2026-06-28T09:00:00Z"),
    ("PT-14", "experience", "0.61", "2026-07-01", "2026-06-28T09:00:00Z"),
    ("PT-14", "travel", "0.72", "2026-07-01", "2026-06-28T09:00:00Z"),
    ("PT-15", "experience", "0.60", "2026-07-01", "2026-06-28T09:00:00Z"),
    ("PT-16", "merchandise", "0.47", "2026-07-01", "2026-06-28T09:00:00Z"),
    ("PT-17", "travel", "0.66", "2026-07-01", "2026-06-28T09:00:00Z"),
    ("PT-18", "experience", "0.58", "2026-07-01", "2026-06-28T09:00:00Z"),
    ("PT-18", "voucher", "0.52", "2026-07-01", "2026-06-28T09:00:00Z"),
    ("PT-13", "travel", "0.88", "2026-09-16", "2026-09-10T09:00:00Z"),
    ("PT-15", "experience", "0.57", "2026-09-16", "2026-09-10T09:00:00Z"),
    ("PT-12", "voucher", "0.58", "2026-07-01", "2026-06-20T09:00:00Z"),
    ("PT-16", "merchandise", "0.45", "2026-04-01", "2026-03-25T09:00:00Z"),
    ("PT-11", "voucher", "0.48", "2026-04-01", "2026-03-25T09:00:00Z"),
    ("PT-13", "travel", "0.92", "2026-11-01", "2026-10-20T09:00:00Z"),
    ("PT-11", "voucher", "0.54", "2026-11-01", "2026-10-20T09:00:00Z"),
    ("PT-15", "experience", "0.62", "2026-11-01", "2026-10-20T09:00:00Z"),
    ("PT-19", "merchandise", "0.50", "2026-07-01", "2026-06-28T09:00:00Z"),
]

PROMOS = [
    # (promo_code, partner_id, share_pct, valid_from, valid_to, recorded_at)
    ("AIRSEPT40", "PT-13", 40, "2026-09-01", "2026-09-15", "2026-08-20T09:00:00Z"),
    ("CINEHALF", "PT-15", 50, "2026-09-05", "2026-09-20", "2026-08-28T09:00:00Z"),
    ("CINEHALF", "PT-15", 50, "2026-09-05", "2026-09-30", "2026-09-21T09:00:00Z"),
    ("STAYSUMMER", "PT-14", 25, "2026-08-01", "2026-08-31", "2026-07-25T09:00:00Z"),
    ("BOOKS30", "PT-16", 30, "2026-09-10", "2026-09-30", "2026-09-01T09:00:00Z"),
    ("GROCER25", "PT-11", 25, "2026-09-01", "2026-09-30", "2026-08-25T09:00:00Z"),
    ("AIRSEPT40", "PT-13", 40, "2026-09-01", "2026-09-20", "2026-10-30T10:20:00Z"),
]

FUNDS = [
    # (partner_id, period, fund_amount, recorded_at)
    ("PT-11", "2026-09", "1010.00", "2026-08-25T09:00:00Z"),
    ("PT-12", "2026-09", "450.00", "2026-08-25T09:00:00Z"),
    ("PT-13", "2026-09", "1480.00", "2026-08-25T09:00:00Z"),
    ("PT-14", "2026-09", "2795.00", "2026-08-25T09:00:00Z"),
    ("PT-15", "2026-09", "685.00", "2026-08-25T09:00:00Z"),
    ("PT-16", "2026-09", "475.00", "2026-08-25T09:00:00Z"),
    ("PT-17", "2026-09", "2940.00", "2026-08-25T09:00:00Z"),
    ("PT-18", "2026-09", "1050.00", "2026-08-25T09:00:00Z"),
    ("PT-14", "2026-09", "2345.00", "2026-10-27T15:00:00Z"),
    ("PT-11", "2026-08", "805.00", "2026-07-25T09:00:00Z"),
    ("PT-13", "2026-08", "1180.00", "2026-07-25T09:00:00Z"),
]

REDEMPTIONS = json.load(open("/workspace/redemptions.json"))

# ---------------------------------------------------------------- latest-row resolution
partner_status = {}
for pid, st, rec in sorted(PARTNERS, key=lambda r: r[2]):
    partner_status[pid] = st

member_expiry = {}
for mid, exp, rec in sorted(MEMBERS, key=lambda r: r[2]):
    member_expiry[mid] = d(exp)

card_member = {}
for cno, mid, rec in sorted(CARDS, key=lambda r: r[2]):
    card_member[cno.replace("-", "").replace(" ", "")] = mid

promo = {}
for code, pid, pct, vf, vt, rec in sorted(PROMOS, key=lambda r: r[5]):
    promo[code] = (pid, pct, d(vf), d(vt))

fund = {}
for pid, per, amt, rec in sorted(FUNDS, key=lambda r: r[3]):
    if per == "2026-09":
        fund[pid] = D(amt)

red = {}
for r in sorted(REDEMPTIONS, key=lambda r: r["recorded_at"]):
    red[r["redemption_id"]] = r

# expiry extensions from MSR (never bring a date forward)
EXT_LOG = []
for key, card, to in MSR_GRANTS:
    mid = card_member[card.replace(" ", "").replace("-", "")]
    new = d(to)
    if new > member_expiry[mid]:
        EXT_LOG.append((key, card, mid, member_expiry[mid], new))
        member_expiry[mid] = new
    else:
        EXT_LOG.append((key, card, mid, member_expiry[mid], None))


def rate_for(pid, cat, on):
    cands = [r for r in RATES if r[0] == pid and r[1] == cat and d(r[3]) <= on]
    if not cands:
        raise SystemExit(f"no point value for {pid}/{cat} on {on}")
    cands.sort(key=lambda r: (r[3], r[4]))
    return D(cands[-1][2]), cands[-1]


# ---------------------------------------------------------------- the run
RUN = "PRS-2609"
in_run, excluded = [], []
for rid, r in red.items():
    on = d(r["redeemed_on"])
    if not (on.year == 2026 and on.month == 9):
        excluded.append((rid, f"redeemed_on {r['redeemed_on']} is not in September 2026"))
        continue
    if partner_status[r["partner_id"]] != "active":
        excluded.append((rid, f"partner {r['partner_id']} has left the coalition"))
        continue
    in_run.append(r)

in_run.sort(key=lambda r: (r["partner_id"], r["redeemed_on"], r["redemption_id"]))

lines = []
for r in in_run:
    on = d(r["redeemed_on"])
    pid, mid, pts = r["partner_id"], r["member_id"], r["points"]
    why = {}
    if r["status"] == "reversed":
        status = "reversed"
    elif on > member_expiry[mid]:
        status = "rejected"
        why["expired"] = member_expiry[mid].isoformat()
    else:
        status = "payable"

    if status == "payable":
        ppp, rrow = rate_for(pid, r["category"], on)
        gross = gbp(D(pts) * ppp / 100)
        pr = promo.get(r["promo_code"] or "")
        if pr and pr[0] == pid and pr[2] <= on <= pr[3]:
            share = gbp(gross * D(pr[1]) / 100)
            why["promo"] = f"{r['promo_code']} {pr[1]}%"
        else:
            share = D("0.00")
            if r["promo_code"]:
                why["promo"] = f"{r['promo_code']} not applied"
        why["ppp"] = str(ppp)
        sv = gross - share
    else:
        gross = share = sv = D("0.00")

    lines.append(dict(redemption_id=r["redemption_id"], partner_id=pid, member_id=mid,
                      points=pts, redeemed_on=r["redeemed_on"], gross_value=gross,
                      partner_share=share, settlement_value=sv, status=status, why=why))

# fund draw, N4: per partner in redeemed_on then redemption_id order
FUND_LOG = {}
for pid in sorted({l["partner_id"] for l in lines}):
    bal = fund[pid]
    FUND_LOG[pid] = dict(fund=bal, first_short=None, deferred_on=[])
    for l in sorted([x for x in lines if x["partner_id"] == pid],
                    key=lambda x: (x["redeemed_on"], x["redemption_id"])):
        if l["status"] == "payable":
            take = min(bal, l["settlement_value"])
            l["settled_now"] = take
            l["deferred"] = l["settlement_value"] - take
            bal -= take
            if l["deferred"] > 0:
                FUND_LOG[pid]["deferred_on"].append((l["redemption_id"], l["deferred"]))
                if FUND_LOG[pid]["first_short"] is None:
                    FUND_LOG[pid]["first_short"] = l["redemption_id"]
        else:
            l["settled_now"] = D("0.00")
            l["deferred"] = D("0.00")
        l["fund_left"] = bal
    FUND_LOG[pid]["used"] = fund[pid] - bal
    FUND_LOG[pid]["left"] = bal

statements = []
for pid in sorted({l["partner_id"] for l in lines}):
    pl = [l for l in lines if l["partner_id"] == pid and l["status"] == "payable"]
    last = sorted([x for x in lines if x["partner_id"] == pid],
                  key=lambda x: (x["redeemed_on"], x["redemption_id"]))[-1]
    statements.append(dict(partner_id=pid, payable_lines=len(pl),
                           points=sum(l["points"] for l in pl),
                           settlement_total=sum((l["settlement_value"] for l in pl), D("0.00")),
                           settled_now=sum((l["settled_now"] for l in pl), D("0.00")),
                           deferred=sum((l["deferred"] for l in pl), D("0.00")),
                           fund_left=last["fund_left"]))

if __name__ == "__main__":
    lines.sort(key=lambda l: (l["partner_id"], l["redeemed_on"], l["redemption_id"]))
    print("=== EXTENSIONS ===")
    for e in EXT_LOG:
        print(e)
    print("\n=== EXCLUDED ===")
    for e in sorted(excluded):
        print(e)
    print(f"\n=== LINES ({len(lines)}) ===")
    for l in lines:
        print(f"{l['redemption_id']} {l['partner_id']} {l['member_id']} {l['redeemed_on']} "
              f"{l['points']:>6} g={l['gross_value']:>8} s={l['partner_share']:>7} "
              f"sv={l['settlement_value']:>8} now={l['settled_now']:>8} def={l['deferred']:>8} "
              f"left={l['fund_left']:>8} {l['status']:<8} {l['why']}")
    print("\n=== STATEMENTS ===")
    for s in statements:
        print(s)
    print("\n=== FUNDS ===")
    for pid, v in FUND_LOG.items():
        print(pid, v)
    print("\n=== TOTALS ===")
    print("partners settled:", len(statements))
    print("settlement total:", sum((s["settlement_total"] for s in statements), D("0.00")))
    print("settled now:", sum((s["settled_now"] for s in statements), D("0.00")))
    print("deferred:", sum((s["deferred"] for s in statements), D("0.00")))
    print("status counts:", {k: sum(1 for l in lines if l["status"] == k)
                             for k in ("payable", "rejected", "reversed")})
