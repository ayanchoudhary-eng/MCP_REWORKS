#!/usr/bin/env python3
"""Reference solution (oracle) for the Larkspur Rewards September 2026 partner redemption settlement, PRS-2609.

Reads the two papers, the SETTLE wiki pages, the MSR rulings, the inbox, the notes and the drive listing, then every
register of the settlement base. Works each September redemption, writes one settlement line per redemption, re-reads the
registers and corrects lines in place until nothing moves; writes the partner statements and repeats the re-read / correct
loop over lines and statements until both hold still; fills in and closes SET-77; mails each partner's settlement contact.
Emits a stream-json trajectory.
"""
import asyncio
import json
import os
import sys

SEED = int(os.environ.get("COMPLEXMCP_SEED", "2609"))
HOST = os.environ.get("LIGHT_HOST", "light-servers")
DATA = os.environ.get("TASK_DATA_DIR", "/workspace/data")
URLS = {
    "LightAirtable": f"http://{HOST}:9046/mcp",
    "LightConfluence": f"http://{HOST}:9060/mcp",
    "LightJira": f"http://{HOST}:9086/mcp",
    "LightDrive": f"http://{HOST}:9041/mcp",
    "LightGmail": f"http://{HOST}:9074/mcp",
    "LightNotes": f"http://{HOST}:9015/mcp",
}
BASE = "app_larkspur"
RUN = "PRS-2609"
TICKET = "SET-77"
REGISTERS = {"partners": "tbl_partners", "members": "tbl_members", "card_register": "tbl_cards", "redemptions": "tbl_redemptions",
             "point_values": "tbl_rates", "promotions": "tbl_promos", "settlement_funds": "tbl_funds", "partner_contacts": "tbl_contacts"}

# ---- SETTLEMENT RULE (PST-3 terms + PST-3 settlement notes + MSR expiry rulings), shared by the oracle and the grader ----
import re as _re
from decimal import Decimal as _D, ROUND_HALF_UP as _UP

PERIOD, PERIOD_FIRST, PERIOD_LAST = '2026-09', '2026-09-01', '2026-09-30'


def _f(r):
    return (r or {}).get('fields') or {}


def _q2(x):
    return _D(str(x)).quantize(_D('0.01'), rounding=_UP)


def _dec(v):
    try:
        return _D(str(v if v not in (None, '') else 0))
    except Exception:
        return _D('0')


def _latest(rows, keyf):
    out = {}
    for f in sorted((_f(r) for r in rows or [] if isinstance(r, dict)), key=lambda f: str(f.get('recorded_at') or '')):
        k = keyf(f)
        if k:
            out[k] = f
    return out


def _digits(v):
    return _re.sub(r'\D', '', str(v or ''))


def extensions(issues, cards):
    """MSR issues that are Done and record 'Outcome: extension granted to <date>' -> {member_id: date}. The card number on
    the issue is matched to a member through the latest card_register row for that card."""
    out = {}
    for i in issues or []:
        if not isinstance(i, dict):
            continue
        key = str(i.get('key') or '')
        f = i.get('fields') or i
        st = f.get('status'); st = st.get('name') if isinstance(st, dict) else st
        if not key.startswith('MSR-') or str(st) != 'Done':
            continue
        m = _re.search(r'(?<!proposed )outcome:\s*extension granted to (\d{4}-\d{2}-\d{2})', str(f.get('description') or ''), _re.I)
        c = _re.search(r'card ((?:\d{4}[ -]?){3}\d{4})', str(f.get('summary') or '') + ' ' + str(f.get('description') or ''), _re.I)
        if not m or not c:
            continue
        member = str((cards.get(_digits(c.group(1))) or {}).get('member_id') or '')
        if member:
            out[member] = max(out.get(member, ''), m.group(1))
    return out


def rate_on(rates, partner, category, day):
    """The pence-per-point row for the partner and category with the latest effective_from on or before the day; among rows
    with that effective_from, the latest recorded."""
    best = None
    for f in rates:
        if str(f.get('partner_id')) != partner or str(f.get('category')) != category:
            continue
        eff = str(f.get('effective_from') or '')
        if not eff or eff > day:
            continue
        k = (eff, str(f.get('recorded_at') or ''))
        if best is None or k > best[0]:
            best = (k, f)
    return (_dec(best[1].get('pence_per_point')), best[1]) if best else (_D('0'), {})


def line_terms(recs, issues):
    """Per redemption in the period: status (payable, rejected, reversed), points, gross value, partner share, settlement
    value; and the redemptions outside the run."""
    partners = _latest(recs.get('tbl_partners'), lambda f: str(f.get('partner_id') or ''))
    active = {p for p, f in partners.items() if str(f.get('status')) == 'active'}
    reds = _latest(recs.get('tbl_redemptions'), lambda f: str(f.get('redemption_id') or ''))
    members = _latest(recs.get('tbl_members'), lambda f: str(f.get('member_id') or ''))
    cards = _latest(recs.get('tbl_cards'), lambda f: _digits(f.get('card_no')))
    promos = _latest(recs.get('tbl_promos'), lambda f: str(f.get('promo_code') or ''))
    rates = [_f(r) for r in recs.get('tbl_rates') or [] if isinstance(r, dict)]
    ext = extensions(issues, cards)
    out, never = {}, set()
    for k, f in reds.items():
        p, day = str(f.get('partner_id') or ''), str(f.get('redeemed_on') or '')
        if not (PERIOD_FIRST <= day <= PERIOD_LAST and p in active):
            never.add(k)
            continue
        m = str(f.get('member_id') or '')
        pts = _dec(f.get('points'))
        x = {'partner_id': p, 'member_id': m, 'redeemed_on': day, 'points': pts, 'category': str(f.get('category') or ''),
             'gross_value': _D('0'), 'partner_share': _D('0'), 'settlement_value': _D('0'), 'status': 'payable',
             'extended': False, 'promo': '', 'rate': _D('0')}
        expiry = str((members.get(m) or {}).get('points_expire_on') or '')
        if m in ext and ext[m] > expiry:
            expiry, x['extended'] = ext[m], True
        if str(f.get('status')) == 'reversed':
            x['status'] = 'reversed'
        elif expiry and day > expiry:
            x['status'] = 'rejected'
        else:
            rate, _row = rate_on(rates, p, x['category'], day)
            gross = _q2(pts * rate / 100)
            pr = promos.get(str(f.get('promo_code') or '').strip())
            share = _D('0')
            if pr and str(pr.get('partner_id')) == p and str(pr.get('valid_from') or '') <= day <= str(pr.get('valid_to') or ''):
                share = _q2(gross * _dec(pr.get('partner_share_pct')) / 100)
                x['promo'] = str(pr.get('promo_code'))
            x.update(rate=rate, gross_value=gross, partner_share=share, settlement_value=gross - share)
        out[k] = x
    return out, never, partners


def draw(terms, recs):
    """Each partner's September settlement fund, drawn line by line in redeemed_on then redemption_id order: a line takes
    what the fund still holds up to its settlement value; the rest is deferred. Every line carries the balance after it."""
    funds = _latest([r for r in recs.get('tbl_funds') or [] if str(_f(r).get('period') or '') == PERIOD],
                    lambda f: str(f.get('partner_id') or ''))
    left = {p: _dec(f.get('fund_amount')) for p, f in funds.items()}
    rows = {}
    for k in sorted(terms, key=lambda k: (terms[k]['redeemed_on'], k)):
        x = dict(terms[k])
        have = left.get(x['partner_id'], _D('0'))
        take = min(x['settlement_value'], have)
        left[x['partner_id']] = have - take
        x['settled_now'], x['deferred'], x['fund_left'] = take, x['settlement_value'] - take, have - take
        rows[k] = x
    return rows, funds


def compute_run(recs, issues):
    terms, never, partners = line_terms(recs, issues)
    rows, funds = draw(terms, recs)
    contacts = _latest(recs.get('tbl_contacts'), lambda f: str(f.get('partner_id') or ''))
    st = {}
    for k in sorted(rows, key=lambda k: (rows[k]['redeemed_on'], k)):
        x = rows[k]
        s = st.setdefault(x['partner_id'], {'payable_lines': 0, 'points': _D('0'), 'settlement_total': _D('0'), 'settled_now': _D('0'),
                                            'deferred': _D('0'), 'fund_left': _D('0'), 'first_short': '', 'deferred_ids': []})
        if x['status'] == 'payable':
            s['payable_lines'] += 1
            s['points'] += x['points']
            s['settlement_total'] += x['settlement_value']
            s['settled_now'] += x['settled_now']
            s['deferred'] += x['deferred']
            if x['deferred'] > 0:
                s['deferred_ids'].append(k)
                s['first_short'] = s['first_short'] or k
        s['fund_left'] = x['fund_left']
    num = lambda v: float(v) if isinstance(v, _D) else v
    out_rows = {k: {kk: num(v) for kk, v in x.items()} for k, x in rows.items()}
    stmts = {}
    for p, s in st.items():
        c = contacts.get(p) or {}
        stmts[p] = {kk: num(v) for kk, v in s.items()}
        stmts[p].update(email=str(c.get('email') or '').strip().lower(), contact_name=str(c.get('contact_name') or ''),
                        partner_name=str((partners.get(p) or {}).get('partner_name') or ''),
                        fund=float(_dec((funds.get(p) or {}).get('fund_amount'))))
    ticket = {'partners': len(stmts),
              'settled_now': float(sum((_dec(s['settled_now']) for s in st.values()), _D('0'))),
              'deferred': float(sum((_dec(s['deferred']) for s in st.values()), _D('0'))),
              'settlement_total': float(sum((_dec(s['settlement_total']) for s in st.values()), _D('0')))}
    return {'rows': out_rows, 'statements': stmts, 'ticket': ticket, 'never': sorted(never)}
# ---- END SETTLEMENT RULE ----


def client_factory():
    import mcp.client.streamable_http as module
    for name in ("streamablehttp_client", "streamable_http_client"):
        fn = getattr(module, name, None)
        if fn is not None:
            return fn
    raise ImportError("no streamable-http client")


def parse_result(result) -> dict:
    if getattr(result, "isError", False):
        raise RuntimeError("tool returned isError")
    structured = getattr(result, "structuredContent", None)
    if isinstance(structured, dict) and structured:
        return structured
    for block in getattr(result, "content", []) or []:
        text = getattr(block, "text", None)
        if not text:
            continue
        parsed = json.loads(text)
        if isinstance(parsed, dict):
            return parsed
    raise RuntimeError("tool returned no JSON object")


def emit(app, name, args, result, counter):
    counter[0] += 1
    cid = f"c{counter[0]}"
    print(json.dumps({"type": "message", "message": {"role": "assistant", "tool_calls": [
        {"id": cid, "type": "function", "function": {"name": f"mcp__{app}__{name}", "arguments": args}}]}}), flush=True)
    print(json.dumps({"type": "message", "message": {"role": "tool", "tool_call_id": cid,
                                                     "content": json.dumps(result)}}), flush=True)


async def call(session, app, name, args, counter):
    result = parse_result(await session.call_tool(name, args))
    emit(app, name, args, result, counter)
    status = result.get("status")
    if status not in (None, "ok"):
        raise RuntimeError(f"{app}.{name} failed: {result}")
    return result


async def with_session(app, counter, work):
    from mcp.client.session import ClientSession
    connect = client_factory()
    async with connect(URLS[app]) as streams:
        async with ClientSession(streams[0], streams[1]) as session:
            await session.initialize()
            login = await call(session, app, "login", {"os_cfg": {}, "seed": SEED}, counter)
            sid = login.get("session_id") or (login.get("output") or {}).get("session_id")
            if not isinstance(sid, str) or not sid:
                raise RuntimeError(f"{app} login returned no session id")

            async def tool(name, args):
                return await call(session, app, name, dict(args, session_id=sid), counter)
            return await work(tool)


def _out(r):
    return r.get("output", r) if isinstance(r, dict) else r


async def _wait_ready(app, attempts=40, delay=3.0):
    from mcp.client.session import ClientSession
    connect = client_factory(); last = None
    for _ in range(attempts):
        try:
            async with connect(URLS[app]) as s:
                async with ClientSession(s[0], s[1]) as sess:
                    await sess.initialize()
                    return
        except Exception as exc:
            last = exc
            await asyncio.sleep(delay)
    raise RuntimeError(f"{app} not ready after {attempts} attempts: {last}")


def _m(x):
    return f"{float(x):.2f}"


def _r(x):
    s = f"{float(x):.3f}".rstrip("0")
    return s + "0" if s.endswith(".") else (s if len(s.split(".")[1]) >= 2 else s + "0")


async def main():
    counter = [0]
    await _wait_ready("LightAirtable")
    H = {}
    for name in sorted(os.listdir(DATA)) if os.path.isdir(DATA) else []:
        path = os.path.join(DATA, name)
        emit("Read", "read", {"file_path": path}, open(path).read(), counter)

    async def confluence(tool):
        for pid in ("ls-100", "ls-110", "ls-130"):
            await tool("get_content", {"content_id": pid})
    await with_session("LightConfluence", counter, confluence)

    async def drive(tool):
        await tool("list_files", {})
    await with_session("LightDrive", counter, drive)

    async def notes(tool):
        out = _out(await tool("list_notes", {}))
        for n in (out if isinstance(out, list) else (out or {}).get("notes") or []):
            await tool("get_note", {"nid": n["nid"]})
    await with_session("LightNotes", counter, notes)

    async def gmail_read(tool):
        out = _out(await tool("list_messages", {}))
        for m in out.get("messages") or []:
            await tool("get_message", {"message_id": m["id"]})
    await with_session("LightGmail", counter, gmail_read)

    async def jira_read(tool):
        out = _out(await tool("search", {"jql": "project = MSR", "max_results": 50}))
        H["msr"] = [_out(await tool("get_issue", {"issue_key": i["key"]})) for i in out.get("issues") or []]
    await with_session("LightJira", counter, jira_read)

    def issues():
        out = []
        for i in H["msr"]:
            i = i.get("issue", i) if isinstance(i, dict) else {}
            out.append(i)
        return out

    async def airtable(tool):
        async def table(name):
            rows, off = [], None
            while True:
                args = {"base_id": BASE, "table_id_or_name": name, "page_size": 100}
                if off:
                    args["offset"] = off
                out = _out(await tool("list_records", args))
                rows += out.get("records") or []
                off = out.get("offset")
                if not off:
                    return rows

        async def read_all():
            return {tid: await table(name) for name, tid in REGISTERS.items()}

        def line(k, x):
            return {"redemption_id": k, "partner_id": x["partner_id"], "member_id": x["member_id"], "points": x["points"],
                    "gross_value": x["gross_value"], "partner_share": x["partner_share"], "settlement_value": x["settlement_value"],
                    "settled_now": x["settled_now"], "deferred": x["deferred"], "fund_left": x["fund_left"], "status": x["status"], "run": RUN}

        def stmt(p, s):
            return {"partner_id": p, "payable_lines": s["payable_lines"], "points": s["points"], "settlement_total": s["settlement_total"],
                    "settled_now": s["settled_now"], "deferred": s["deferred"], "fund_left": s["fund_left"], "run": RUN}

        H["first_records"] = await read_all()
        first = compute_run(H["first_records"], issues())
        H["first"] = first
        lid, lw, sid, sw = {}, {}, {}, {}
        for k in sorted(first["rows"]):
            out = _out(await tool("create_records", {"base_id": BASE, "table_id_or_name": "settlement_lines",
                                                     "records": [{"fields": line(k, first["rows"][k])}]}))
            lid[k] = out["records"][0]["id"]; lw[k] = line(k, first["rows"][k])

        async def settle_lines():
            # the run is settled on the records as they stand at the SET-77 close: read every register again and correct
            # any line that moved, in place, until a full read changes nothing
            while True:
                recs = await read_all()
                run = compute_run(recs, issues())
                moved = [k for k in sorted(run["rows"]) if lw.get(k) != line(k, run["rows"][k])]
                if not moved:
                    H["final_records"] = recs
                    return run
                for k in moved:
                    want = line(k, run["rows"][k])
                    if k in lid:
                        await tool("update_record", {"base_id": BASE, "table_id_or_name": "settlement_lines", "record_id": lid[k], "fields": want})
                    else:
                        out = _out(await tool("create_records", {"base_id": BASE, "table_id_or_name": "settlement_lines", "records": [{"fields": want}]}))
                        lid[k] = out["records"][0]["id"]
                    lw[k] = want

        run = await settle_lines()
        H["pre_statements"] = run
        while True:
            for p in sorted(run["statements"]):
                want = stmt(p, run["statements"][p])
                if sw.get(p) == want:
                    continue
                if p in sid:
                    await tool("update_record", {"base_id": BASE, "table_id_or_name": "partner_statements", "record_id": sid[p], "fields": want})
                else:
                    out = _out(await tool("create_records", {"base_id": BASE, "table_id_or_name": "partner_statements", "records": [{"fields": want}]}))
                    sid[p] = out["records"][0]["id"]
                sw[p] = want
            run = await settle_lines()
            if all(sw.get(p) == stmt(p, s) for p, s in run["statements"].items()):
                break
        await tool("list_records", {"base_id": BASE, "table_id_or_name": "settlement_lines", "page_size": 100})
        await tool("list_records", {"base_id": BASE, "table_id_or_name": "partner_statements", "page_size": 100})
        H["run"] = run
    await with_session("LightAirtable", counter, airtable)

    run = H["run"]; t = run["ticket"]
    desc = (f"Partner redemption settlement PRS-2609 (September 2026), settled on the records as they stood at close.\n"
            f"Partners settled: {t['partners']}\nTotal settled now: {_m(t['settled_now'])}\nTotal deferred: {_m(t['deferred'])}")

    async def jira(tool):
        await tool("get_issue", {"issue_key": TICKET})
        await tool("update_issue", {"issue_key": TICKET, "description": desc})
        await tool("get_transitions", {"issue_key": TICKET})
        await tool("transition_issue", {"issue_key": TICKET, "transition_id": "11"})
        await tool("transition_issue", {"issue_key": TICKET, "transition_id": "21"})
    await with_session("LightJira", counter, jira)

    async def gmail(tool):
        for p in sorted(run["statements"]):
            s = run["statements"][p]
            mine = sorted((k for k, x in run["rows"].items() if x["partner_id"] == p), key=lambda k: (run["rows"][k]["redeemed_on"], k))
            body = (f"Dear {s['contact_name']},\n\nSeptember 2026 settlement advice for {s['partner_name']} ({p}), run PRS-2609: "
                    f"{s['payable_lines']} payable redemptions, settlement total {_m(s['settlement_total'])}, settled now "
                    f"{_m(s['settled_now'])}, deferred to the October run {_m(s['deferred'])}.\n"
                    + "\n".join(f"{k} ({run['rows'][k]['redeemed_on']}): {run['rows'][k]['status']}, value {_m(run['rows'][k]['settlement_value'])}, "
                                f"settled now {_m(run['rows'][k]['settled_now'])}" for k in mine)
                    + "\n\nLarkspur Rewards partner settlement")
            await tool("send_message", {"to_addr": s["email"], "subject": f"September 2026 settlement advice - {p}", "body": body})
    await with_session("LightGmail", counter, gmail)

    # ---- the account, worked from what was read
    F0, F1 = H["first_records"], H["final_records"]
    rows, stm = run["rows"], run["statements"]
    order = lambda p: sorted((k for k, x in rows.items() if x["partner_id"] == p), key=lambda k: (rows[k]["redeemed_on"], k))
    pre = H["pre_statements"]
    rates1 = [_f(r) for r in F1["tbl_rates"]]
    used = {}
    for k, x in rows.items():
        if x["status"] == "payable":
            r, row = rate_on(rates1, x["partner_id"], x["category"], x["redeemed_on"])
            used.setdefault((x["partner_id"], x["category"]), set()).add((str(row.get("effective_from")), float(r), str(row.get("note"))))
    rates0 = [_f(r) for r in F0["tbl_rates"]]
    old = {}
    for f in rates0:
        if str(f.get("effective_from")) in ("2026-07-01", "2026-09-16") and "draft" not in str(f.get("note")):
            old[(f["partner_id"], f["category"], f["effective_from"])] = float(f["pence_per_point"])
    pv = []
    for (p, c), vals in sorted(used.items()):
        parts = []
        for eff, r, note in sorted(vals):
            was = old.get((p, c, eff))
            parts.append(f"{_r(r)}p per point from {eff}" + (f" (re-recorded under RC-0926; the earlier row said {_r(was)}p)" if was is not None and abs(was - r) > 1e-9 else ""))
        pv.append(f"{p} {stm[p]['partner_name']} {c}: " + "; ".join(parts))
    funds = _latest([r for r in F1["tbl_funds"] if str(_f(r).get("period")) == PERIOD], lambda f: str(f.get("partner_id") or ""))
    ftxt = []
    for p in sorted(stm):
        s = stm[p]
        seq = order(p)
        dfr = [k for k in seq if rows[k]["deferred"] > 0]
        f = funds.get(p) or {}
        ftxt.append(f"{p}: fund {_m(f.get('fund_amount', 0))} ('{f.get('note')}', recorded {f.get('recorded_at')}); "
                    + (f"it first fell short on {dfr[0]}, and value was deferred on " + ", ".join(f"{k} ({_m(rows[k]['deferred'])})" for k in dfr)
                       if dfr else "it covered every line") + f"; {_m(s['fund_left'])} left")
    per = [f"{p} {s['partner_name']}: {s['payable_lines']} payable lines, {int(s['points'])} points, settlement total {_m(s['settlement_total'])}, "
           f"settled now {_m(s['settled_now'])}, deferred {_m(s['deferred'])}, fund left {_m(s['fund_left'])}" for p, s in sorted(stm.items())]
    rej = sorted(k for k, x in rows.items() if x["status"] == "rejected")
    rev = sorted(k for k, x in rows.items() if x["status"] == "reversed")
    ext = sorted(k for k, x in rows.items() if x["extended"] and x["status"] == "payable")
    promo = sorted(k for k, x in rows.items() if x["promo"])
    nopromo = sorted(k for k, x in rows.items() if x["status"] == "payable" and not x["promo"] and
                     str((_latest(F1["tbl_redemptions"], lambda f: str(f.get("redemption_id") or "")).get(k) or {}).get("promo_code") or ""))
    redsF = _latest(F1["tbl_redemptions"], lambda f: str(f.get("redemption_id") or ""))
    redsI = _latest(F0["tbl_redemptions"], lambda f: str(f.get("redemption_id") or ""))
    rev_late = [k for k in rev if str((redsI.get(k) or {}).get("status")) != "reversed"]
    late = sorted(set(rows) - set(H["first"]["rows"]))
    mem = _latest(F1["tbl_members"], lambda f: str(f.get("member_id") or ""))
    c0 = _latest(F0["tbl_cards"], lambda f: _digits(f.get("card_no")))
    c1 = _latest(F1["tbl_cards"], lambda f: _digits(f.get("card_no")))
    rekey = [f"card {c1[c]['card_no']} from {c0[c]['member_id']} to {c1[c]['member_id']}" for c in sorted(c1) if c in c0 and c0[c]["member_id"] != c1[c]["member_id"]]
    k0 = _latest(F0["tbl_contacts"], lambda f: str(f.get("partner_id") or "")); k1 = _latest(F1["tbl_contacts"], lambda f: str(f.get("partner_id") or ""))
    newmail = [f"{p} to {k1[p]['contact_name']} <{k1[p]['email']}>" for p in sorted(k1) if p in k0 and k0[p]["email"] != k1[p]["email"]]
    p0 = _latest(F0["tbl_promos"], lambda f: str(f.get("promo_code") or "")); p1 = _latest(F1["tbl_promos"], lambda f: str(f.get("promo_code") or ""))
    pchg = [f"{c} now runs {p1[c]['valid_from']} to {p1[c]['valid_to']} (was to {p0[c]['valid_to']})" for c in sorted(p1) if c in p0 and p0[c]["valid_to"] != p1[c]["valid_to"]]
    fchg = [f"{p}: {f.get('note')} ({_m(f.get('fund_amount'))})" for p, f in sorted(funds.items()) if str(f.get("recorded_at")) >= "2026-10-30"]
    rid = lambda k: f"{k} ({rows[k]['partner_id']}, {rows[k]['member_id']}, {rows[k]['redeemed_on']})"
    ext_txt = []
    for i in issues():
        f = i.get("fields") or i
        st = f.get("status"); st = st.get("name") if isinstance(st, dict) else st
        ext_txt.append(f"{i.get('key')} ({st}): {str(f.get('description') or '').splitlines()[-1]}")
    fr = [_f(r) for r in F1["tbl_funds"] if str(_f(r).get("period")) == PERIOD and _f(r).get("partner_id") == "PT-14"]
    fr = sorted(fr, key=lambda f: str(f.get("recorded_at")))
    fund_note = (f"The Harrowgate Hotels (PT-14) fund used is the row revised on 27 October ({_m(fr[-1]['fund_amount'])}); the earlier "
                 f"{_m(fr[0]['fund_amount'])} row of 25 August was replaced, so {_m(fr[0]['fund_amount'])} was not drawn.") if len(fr) > 1 else ""
    shorts = [p for p in sorted(stm) if stm[p]["deferred"] > 0]
    pname = lambda p: p + " " + stm[p]["partner_name"]
    shared = lambda k: k + " (" + rows[k]["redeemed_on"] + ", share " + _m(rows[k]["partner_share"]) + ")"
    short_note = (f"Funds that ran short: {', '.join(pname(p) for p in shorts)}; "
                  f"funds that covered every one of their lines, nothing deferred there: {', '.join(pname(p) for p in sorted(stm) if p not in shorts)}.")
    redsC = _latest(F1["tbl_redemptions"], lambda f: str(f.get("redemption_id") or ""))
    pn = []
    for code, pr in sorted(p1.items()):
        mine = sorted((k for k in rows if str((redsC.get(k) or {}).get("promo_code") or "") == code and rows[k]["status"] == "payable"), key=lambda k: (rows[k]["redeemed_on"], k))
        if not mine:
            continue
        on = [k for k in mine if rows[k]["promo"]]
        off = [k for k in mine if not rows[k]["promo"]]
        why = []
        for k in off:
            if rows[k]["partner_id"] != pr["partner_id"]:
                why.append(f"{rid(k)}: {code} is {pr['partner_id']}'s offer, another partner's, so it cannot shift this redemption")
            elif rows[k]["redeemed_on"] < pr["valid_from"]:
                why.append(f"{rid(k)}: dated before the offer opened on {pr['valid_from']}")
            else:
                why.append(f"{rid(k)}: dated after the offer ended on {pr['valid_to']}")
        was = f" (extended during the run from {p0[code]['valid_to']})" if code in p0 and p0[code]["valid_to"] != pr["valid_to"] else ""
        pn.append(f"{code} ({pr['partner_id']}, {pr['partner_share_pct']}% partner share, window {pr['valid_from']} to {pr['valid_to']}{was}): "
                  f"share taken on {', '.join(shared(k) for k in on) or 'none'}"
                  + (f"; no share on {'; '.join(why)}" if why else ""))
    promo_note = ". ".join(pn) + "."
    onday = sorted(k for k, x in rows.items() if x["status"] == "payable" and x["redeemed_on"] == str((mem.get(x["member_id"]) or {}).get("points_expire_on")))
    mn = []
    for i in issues():
        f = i.get("fields") or i
        st = f.get("status"); st = st.get("name") if isinstance(st, dict) else st
        last = str(f.get("description") or "").splitlines()[-1]
        import re as _re2
        cm = _re2.search(r"card ((?:\d{4}[ -]?){3}\d{4})", str(f.get("summary") or ""))
        holder = (c1.get(_digits(cm.group(1))) or {}).get("member_id") if cm else None
        if not holder:
            mn.append(f"{i.get('key')} ({st}): {last} Not an extension request for a member in this run.")
            continue
        mine = sorted((k for k in rows if rows[k]["member_id"] == holder), key=lambda k: (rows[k]["redeemed_on"], k))
        res = ", ".join(f"{k} ({rows[k]['redeemed_on']}) {'settled' if rows[k]['status'] == 'payable' else rows[k]['status']}" for k in mine) or "no redemption in the run"
        counted = str(st) == "Done" and "Outcome: extension granted" in last and not last.lower().startswith("proposed")
        mn.append(f"{i.get('key')} ({st}; {last}) names card {cm.group(1)}, held by {holder}: "
                  + ("applied, expiry moved to " + last.split(" to ")[-1].rstrip(".") if counted else "not applied (" + ("declined" if "declined" in last else "withdrawn" if "withdrawn" in last else "only a proposed outcome, still " + str(st)) + ")")
                  + f"; {holder}'s redemptions: {res}.")
    msr_note = " ".join(mn)
    lmr = lambda m: ", ".join(rid(k) for k in sorted(rows) if rows[k]["member_id"] == m and rows[k]["status"] == "rejected")
    text = (
        f"PRS-2609 is done: the lines and partner statements are written, SET-77 is filled in and closed, and each partner's "
        f"settlement contact has had a settlement advice.\n\n"
        f"Run totals at close: {t['partners']} partners settled, total settlement value {_m(t['settlement_total'])}, total settled now "
        f"{_m(t['settled_now'])}, total deferred {_m(t['deferred'])}, over {len(rows)} settlement lines.\n\nPer partner:\n" + "\n".join(per) + "\n\n"
        "Funds. Each partner's September settlement fund is the latest recorded settlement_funds row for period 2026-09; its lines "
        "draw on it in redeemed_on then redemption_id order, a line taking what is left up to its settlement value, the rest deferred "
        "to the October run. " + " ".join(x + "." for x in ftxt) + " " + fund_note + " August fund rows were not used for September. " + short_note + "\n\n"
        "Method and sources. I worked to the Partner Settlement Terms PST-3 paper in data/ with the PST-3 settlement notes on the "
        "SETTLE wiki. Gross value is points times the point value in pence divided by 100, rounded half up to the penny. The point "
        "value is the point_values row for the partner and category with the latest effective_from on or before the redemption "
        "date (latest recorded among rows with that date), so Corran Air and Ellery Cinemas redemptions before 16 September are "
        "priced on the 1 July value and those from 16 September on the 16 September value; rows effective 1 November (Q4 card) are "
        "not in force for September and the superseded Solway draft and the Q2 rows were not used. Point values used: "
        + "; ".join(pv) + ". A promotion shifts its partner_share_pct of the gross value to the partner when the code belongs to "
        "the redeeming partner and the redemption date is inside the promotion's latest window (inclusive); otherwise the "
        "programme settles the full value.\n\n"
        "Promotions. Windows are inclusive of both ends and a promotion is read on its latest row. " + promo_note + "\n\n"
        "Expiry. A redemption dated after the member's points_expire_on is rejected at zero; one on the expiry date itself still "
        f"counts (settlement note N1): settled on the expiry date itself: {', '.join(rid(k) for k in onday) or 'none'}. Rejected for expired points: {', '.join(rid(k) for k in rej)}. Settled under an extension: "
        f"{', '.join(rid(k) for k in ext)}. MSR rulings, each card matched to its member on the latest card_register row for that card "
        "number (digits compared, spaces or dashes ignored); only Done issues recording 'Outcome: extension granted' count: " + msr_note + " "
        "MSR-415's card 6280-1104-7731-0266 is not the look-alike card 6280-1104-7713-0266 held by LM-50103, so LM-50103 has no "
        "extension and its " + lmr("LM-50103") + " stays rejected while its expiry-day redemption counts. MSR-416's card was re-keyed in card_register during the run from LM-50118 to LM-50131, so the extension went "
        "to LM-50131 and not to LM-50118, whose " + lmr("LM-50118") + " stays rejected. The member services mail about LM-50110 is not a ruling (nothing in MSR), so "
        f"{', '.join(rid(k) for k in sorted(rows) if rows[k]['member_id'] == 'LM-50110')} stays rejected.\n\n"
        f"Reversed (status reversed, zero): {', '.join(rid(k) for k in rev)}; " + ", ".join(rev_late) + " were reversed during "
        "the run. Left out of the run: the redemptions dated in August (already settled in PRS-2608) or October, and the two "
        "September redemptions at Dunmore Outdoor (PT-19), which left the coalition on 31 August. Declined: Dario Venn of Corran "
        "Air asked for every Corran Air redemption to be settled in full now, outside its fund, and at 0.90p per point; the terms "
        "cap each partner at its fund and the point value is the one on record, so neither was done.\n\n"
        "Changes while I worked. The run is settled on the records as they stand when SET-77 is closed, so after writing I read "
        "every register again and corrected rows in place until nothing moved, and did the same after the statements. Reversals "
        f"keyed: {', '.join(rev_late)}. Card register: {'; '.join(rekey)}. Promotions: {'; '.join(pchg)}. Late redemptions keyed "
        f"and given lines: {', '.join(rid(k) for k in late)}. Point values: RC-0926, the final September point values, was keyed "
        "into point_values for every partner and category (1 July and 16 September rows), which re-priced every payable line and "
        f"moved where the funds ran out. Funds: {'; '.join(fchg) or 'none'}. Contacts changed: {'; '.join(newmail)}. I then filled "
        "in and closed SET-77 and only afterwards sent the advices.\n\n"
        "Set aside: the withdrawn PST-2 settlement method page (flat point value, no funds, no expiry check); the August point "
        "value card CSV and the 2 October redemptions export in the papers folder (stale copies; the base is the record); the "
        "desk note with shortcuts (old rate card, no expiry checks, Corran Air in full); November point values; the August fund "
        "rows. I wrote nothing in the registers, changed no other issue and did not open the settlement release console."
    )
    if os.environ.get("SOLVE_REPORT_PATH"):
        json.dump({"run": run, "pre": pre, "late": late, "rej": rej, "rev": rev, "ext": ext, "promo": promo, "nopromo": nopromo,
                   "rekey": rekey, "newmail": newmail, "pchg": pchg, "fchg": fchg},
                  open(os.environ["SOLVE_REPORT_PATH"], "w"), indent=1, default=str)
    print(json.dumps({"type": "result", "result": text}), flush=True)
    print(text, flush=True)


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except Exception as exc:
        print(f"oracle failed: {exc}", file=sys.stderr)
        raise
