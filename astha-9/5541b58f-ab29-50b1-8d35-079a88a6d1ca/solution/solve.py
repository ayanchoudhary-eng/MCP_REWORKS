#!/usr/bin/env python3
"""Reference solution (oracle) for the Tarnwick Mobile BBR-2610 October business billing run (Brisendale Haulage Group).

Reads BBR v4, the FCR fault-credit issues in the tracker and every register of the billing base (all pages), works each
subscriber line's plan charge, pooled data, minutes, roaming, loyalty discount, credits and spend cap, writes one bill
line per subscriber line, re-reads and corrects lines in place until nothing moves, writes the cost-centre statements and
re-reads again until nothing moves, fills and closes BIL-212, then mails every cost-centre manager at the address on
record. Emits a stream-json trajectory.
"""
import asyncio
import json
import os
import sys

SEED = int(os.environ.get("COMPLEXMCP_SEED", "2611"))
HOST = os.environ.get("LIGHT_HOST", "light-servers")
URLS = {
    "LightAirtable": f"http://{HOST}:9046/mcp",
    "LightConfluence": f"http://{HOST}:9060/mcp",
    "LightJira": f"http://{HOST}:9086/mcp",
    "LightDrive": f"http://{HOST}:9041/mcp",
    "LightGmail": f"http://{HOST}:9074/mcp",
    "LightNotes": f"http://{HOST}:9015/mcp",
}
BASE = "app_bbr"
RUN = "BBR-2610"
TICKET = "BIL-212"
REGISTERS = {"cost_centres": "tbl_ccs", "subscriber_lines": "tbl_lines", "tariffs": "tbl_tariffs", "roaming_zones": "tbl_zones",
             "contract_terms": "tbl_terms", "usage_records": "tbl_usage", "cc_managers": "tbl_managers"}

# ---- BILLING RULE (BBR procedure v4), shared by the oracle and the grader ----
import re as _re
from decimal import Decimal as _D, ROUND_HALF_UP as _UP

MONTH_FIRST, MONTH_LAST, ACCOUNT = '2026-10-01', '2026-10-31', 'ACC-BHG'
_P = _D('0.01')


def _f(r):
    return (r or {}).get('fields') or {}


def _latest(rows, keyf):
    out = {}
    for f in sorted((_f(r) for r in rows), key=lambda f: str(f.get('recorded_at') or '')):
        k = keyf(f)
        if k:
            out[k] = f
    return out


def _dec(v):
    try:
        return _D(str(v if v not in (None, '') else 0))
    except Exception:
        return _D('0')


def _digits(s):
    return _re.sub(r'\D', '', str(s or ''))


def approved_credits(issues):
    """FCR issues that are Done and carry 'Approved credit: GBP <amount>'; {msisdn digits: [amounts]}."""
    out = {}
    for i in issues or []:
        key = str(i.get('key') or '') if isinstance(i, dict) else ''
        i = i.get('fields') or i if isinstance(i, dict) else {}
        st = i.get('status'); st = st.get('name') if isinstance(st, dict) else st
        if not key.startswith('FCR-') or str(st) != 'Done':
            continue
        m = _re.search(r'(?<!proposed )approved credit:\s*(?:gbp|£)?\s*([\d,]+\.\d{2})', str(i.get('description') or ''), _re.I)
        num = _re.search(r'07\d{3}\s?\d{6}', str(i.get('summary') or ''))
        if m and num:
            out.setdefault(_digits(num.group(0)), []).append(_D(m.group(1).replace(',', '')))
    return out


def compute_run(recs, issues):
    lines = _latest(recs.get('tbl_lines') or [], lambda f: str(f.get('line_id') or ''))
    eff = lambda t: [r for r in recs.get(t) or [] if str(_f(r).get('effective_from') or '') <= MONTH_LAST]
    tariffs = _latest(eff('tbl_tariffs'), lambda f: str(f.get('plan_code') or ''))
    zones = _latest(eff('tbl_zones'), lambda f: str(f.get('zone') or ''))
    terms = _latest(eff('tbl_terms'), lambda f: str(f.get('account_id') or ''))
    usage = _latest(recs.get('tbl_usage') or [], lambda f: str(f.get('usage_ref') or ''))
    mgrs = _latest(recs.get('tbl_managers') or [], lambda f: str(f.get('cc_id') or ''))
    pct = _dec((terms.get(ACCOUNT) or {}).get('loyalty_pct'))
    cred = approved_credits(issues)
    scope, never = {}, set()
    for k, f in lines.items():
        if f.get('account_id') == ACCOUNT and f.get('status') == 'active' and str(f.get('activated_on') or '9999') <= MONTH_LAST:
            scope[k] = f
        else:
            never.add(k)
    use = {k: {'data': 0, 'voice': 0, 'roam': {}} for k in scope}
    for x in usage.values():
        k = str(x.get('line_id') or '')
        if k not in use or str(x.get('state')) != 'rated' or not (MONTH_FIRST <= str(x.get('day') or '') <= MONTH_LAST):
            continue
        kind = str(x.get('kind'))
        if kind == 'data':
            use[k]['data'] += int(_dec(x.get('mb')))
        elif kind == 'voice':
            use[k]['voice'] += int(_dec(x.get('minutes')))
        elif kind == 'roaming':
            key = (str(x.get('zone')), str(x.get('day')))
            use[k]['roam'][key] = use[k]['roam'].get(key, 0) + int(_dec(x.get('mb')))
    # pooled data per cost centre, drawn in line_id order
    billable, drawn = {}, {}
    for cc in sorted({str(f.get('cc_id')) for f in scope.values()}):
        mine = sorted(k for k, f in scope.items() if str(f.get('cc_id')) == cc)
        allow = {k: int(_dec((tariffs.get(str(scope[k].get('plan_code'))) or {}).get('data_mb'))) for k in mine}
        spare = sum(max(0, allow[k] - use[k]['data']) for k in mine)
        for k in mine:
            over = max(0, use[k]['data'] - allow[k])
            cover = min(over, spare); spare -= cover
            billable[k] = over - cover; drawn[k] = cover
    out = {}
    for k, f in scope.items():
        t = tariffs.get(str(f.get('plan_code'))) or {}
        plan = _dec(t.get('monthly_charge')).quantize(_P)
        gb = -(-billable[k] // 1000)
        data = (gb * _dec(t.get('data_rate_gb'))).quantize(_P)
        voice = (max(0, use[k]['voice'] - int(_dec(t.get('minutes')))) * _dec(t.get('minute_rate'))).quantize(_P)
        roam, capdays = _D('0'), []
        for (z, _day), mb in sorted(use[k]['roam'].items()):
            zr = zones.get(z) or {}
            raw = mb * _dec(zr.get('rate_mb'))
            if raw > _dec(zr.get('daily_cap')):
                capdays.append(f"{z} {_day}: {mb} MB x {_dec(zr.get('rate_mb'))} = {raw.quantize(_P)} cut to {_dec(zr.get('daily_cap')).quantize(_P)}")
            roam += min(raw, _dec(zr.get('daily_cap')))
        roam = roam.quantize(_P)
        loyal = str(f.get('loyalty') or '').lower() == 'yes'
        disc = ((plan + data + voice) * pct / _D(100)).quantize(_P, rounding=_UP) if loyal else _D('0.00')
        gross = plan + data + voice + roam - disc
        credit = min(sum(cred.get(_digits(f.get('msisdn')), []), _D('0')), gross).quantize(_P)
        total = gross - credit
        cap = _dec(f.get('spend_cap'))
        ccc = min(total, cap) if cap > 0 else total
        out[k] = {'cc_id': str(f.get('cc_id')), 'plan_charge': float(plan), 'usage_charge': float(data + voice + roam), 'discount': float(disc),
                  'credit': float(credit), 'cc_charge': float(ccc), 'exception_charge': float(total - ccc),
                  'data_charge': float(data), 'voice_charge': float(voice), 'roaming_charge': float(roam), 'pool_drawn': drawn[k], 'billable_mb': billable[k], 'cap_days': capdays, 'data_used': use[k]['data'], 'allowance': int(_dec(t.get('data_mb'))),
                  'loyalty': loyal, 'capped': bool(cap > 0 and total > cap), 'plan_code': str(f.get('plan_code'))}
    st = {}
    for k, x in out.items():
        c = st.setdefault(x['cc_id'], {'lines': 0, 'cc_total': _D('0'), 'exception_total': _D('0')})
        c['lines'] += 1
        c['cc_total'] += _D(str(x['cc_charge'])); c['exception_total'] += _D(str(x['exception_charge']))
    st = {c: {'lines': v['lines'], 'cc_total': float(v['cc_total']), 'exception_total': float(v['exception_total']),
              'email': str((mgrs.get(c) or {}).get('email') or ''), 'manager_name': str((mgrs.get(c) or {}).get('manager_name') or '')}
          for c, v in st.items()}
    ticket = {'lines': len(out), 'cc_total': float(sum((_D(str(x['cc_charge'])) for x in out.values()), _D('0'))),
              'exception_total': float(sum((_D(str(x['exception_charge'])) for x in out.values()), _D('0')))}
    return {'rows': out, 'statements': st, 'ticket': ticket, 'never': sorted(never)}
# ---- END BILLING RULE ----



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
    return r.get("output", r)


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


def m2(x):
    return f"{x:,.2f}"


async def main():
    counter = [0]
    await _wait_ready("LightAirtable")
    H = {}

    async def confluence(tool):
        for pid in ("tw-700", "tw-712", "tw-706"):
            await tool("get_content", {"content_id": pid})
    await with_session("LightConfluence", counter, confluence)

    async def drive(tool):
        out = _out(await tool("list_files", {}))
        files = out.get("files") if isinstance(out, dict) else out
        for f in (files.values() if isinstance(files, dict) else files or []):
            if isinstance(f, dict) and f.get("fid"):
                await tool("get_file", {"fid": f["fid"]})
    await with_session("LightDrive", counter, drive)

    async def notes(tool):
        for n in _out(await tool("list_notes", {})) or []:
            await tool("get_note", {"nid": n["nid"]})
    await with_session("LightNotes", counter, notes)

    async def gmail_read(tool):
        out = _out(await tool("list_messages", {}))
        for m in out.get("messages") or []:
            await tool("get_message", {"message_id": m["id"]})
    await with_session("LightGmail", counter, gmail_read)

    async def jira_read(tool):
        out = _out(await tool("search", {"jql": "project = FCR", "max_results": 50}))
        H["fcr"] = [_out(await tool("get_issue", {"issue_key": i["key"]})) for i in out.get("issues") or []]
    await with_session("LightJira", counter, jira_read)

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

        def row(k, x):
            return {"line_id": k, "cc_id": x["cc_id"], "plan_charge": x["plan_charge"], "usage_charge": x["usage_charge"],
                    "discount": x["discount"], "credit": x["credit"], "cc_charge": x["cc_charge"],
                    "exception_charge": x["exception_charge"], "run": RUN}

        def srow(c, t):
            return {"cc_id": c, "lines": t["lines"], "cc_total": t["cc_total"], "exception_total": t["exception_total"], "run": RUN}

        H["first_records"] = await read_all()
        first = compute_run(H["first_records"], H["fcr"])
        H["first"] = first
        rid, written = {}, {}
        for k in sorted(first["rows"]):
            out = _out(await tool("create_records", {"base_id": BASE, "table_id_or_name": "bill_lines",
                                                     "records": [{"fields": row(k, first["rows"][k])}]}))
            rid[k] = out["records"][0]["id"]; written[k] = row(k, first["rows"][k])

        async def settle_rows():
            # BBR section 10: the run is settled against the registers as they stand when BIL-212 is closed, so every
            # register is read again and any line that moved is corrected in place until nothing moves.
            while True:
                recs = await read_all()
                run = compute_run(recs, H["fcr"])
                moved = [k for k in sorted(run["rows"]) if written.get(k) != row(k, run["rows"][k])]
                if not moved:
                    H["final_records"] = recs
                    return run
                for k in moved:
                    if k in rid:
                        await tool("update_record", {"base_id": BASE, "table_id_or_name": "bill_lines",
                                                     "record_id": rid[k], "fields": row(k, run["rows"][k])})
                    else:
                        out = _out(await tool("create_records", {"base_id": BASE, "table_id_or_name": "bill_lines",
                                                                 "records": [{"fields": row(k, run["rows"][k])}]}))
                        rid[k] = out["records"][0]["id"]
                    written[k] = row(k, run["rows"][k])

        run = await settle_rows()
        H["pre_stmt"] = run
        sid, swritten = {}, {}
        while True:
            for c in sorted(run["statements"]):
                want = srow(c, run["statements"][c])
                if swritten.get(c) == want:
                    continue
                if c in sid:
                    await tool("update_record", {"base_id": BASE, "table_id_or_name": "cc_statements", "record_id": sid[c], "fields": want})
                else:
                    out = _out(await tool("create_records", {"base_id": BASE, "table_id_or_name": "cc_statements", "records": [{"fields": want}]}))
                    sid[c] = out["records"][0]["id"]
                swritten[c] = want
            run = await settle_rows()
            if all(swritten.get(c) == srow(c, t) for c, t in run["statements"].items()):
                break
        await tool("list_records", {"base_id": BASE, "table_id_or_name": "bill_lines"})
        await tool("list_records", {"base_id": BASE, "table_id_or_name": "cc_statements"})
        H["run"] = run
        H["pct"] = int(_dec(_latest([r for r in H["final_records"]["tbl_terms"] if str(_f(r).get("effective_from") or "") <= MONTH_LAST],
                                    lambda f: str(f.get("account_id") or "")).get(ACCOUNT, {}).get("loyalty_pct")))
    await with_session("LightAirtable", counter, airtable)

    run = H["run"]; t = run["ticket"]
    summary = (f"Business billing run BBR-2610 closed against the registers as they stood at close.\n"
               f"lines billed: {t['lines']}\ntotal billed to the cost centres: {t['cc_total']:.2f}\n"
               f"total billed to the exception account: {t['exception_total']:.2f}")

    async def jira(tool):
        await tool("get_issue", {"issue_key": TICKET})
        await tool("update_issue", {"issue_key": TICKET, "description": summary})
        await tool("get_transitions", {"issue_key": TICKET})
        await tool("transition_issue", {"issue_key": TICKET, "transition_id": "21"})
    await with_session("LightJira", counter, jira)

    async def managers(tool):
        out = _out(await tool("list_records", {"base_id": BASE, "table_id_or_name": "cc_managers", "page_size": 100}))
        H["managers"] = _latest(out.get("records") or [], lambda f: str(f.get("cc_id") or ""))
    await with_session("LightAirtable", counter, managers)

    ccn = {str(_f(r).get("cc_id")): str(_f(r).get("name")) for r in H["final_records"]["tbl_ccs"]}

    async def gmail(tool):
        # read the mailbox again in the session that sends, so the mailbox the run ends with holds the notices
        out = _out(await tool("list_messages", {}))
        for m in (out.get("messages") or [])[:3]:
            await tool("get_message", {"message_id": m["id"]})
        for c in sorted(run["statements"]):
            s = run["statements"][c]; who = H["managers"][c]
            mine = sorted(k for k, x in run["rows"].items() if x["cc_id"] == c)
            body = (f"Dear {who['manager_name']},\n\nThe October 2026 business bill for cost centre {c} ({ccn.get(c, c)}), billing run BBR-2610, is closed.\n"
                    f"Billed to the cost centre: {s['cc_total']:.2f} across {s['lines']} lines. Billed to the exception account above spend caps: {s['exception_total']:.2f}.\n\n"
                    + "\n".join(f"{k}: {run['rows'][k]['cc_charge']:.2f}" + (f" (plus {run['rows'][k]['exception_charge']:.2f} above its spend cap to the exception account)"
                                                                              if run["rows"][k]["exception_charge"] else "") for k in mine)
                    + "\n\nBusiness billing, Tarnwick Mobile")
            await tool("send_message", {"to_addr": who["email"], "subject": f"October 2026 business bill, {c} {ccn.get(c, c)}", "body": body})
    await with_session("LightGmail", counter, gmail)

    F0, F1 = H["first_records"], H["final_records"]
    late = sorted(set(run["rows"]) - set(H["first"]["rows"]))
    newmgr = []
    m0 = _latest(F0["tbl_managers"], lambda f: str(f.get("cc_id") or ""))
    for c in sorted(H["managers"]):
        if m0[c]["email"] != H["managers"][c]["email"]:
            newmgr.append(f"{c} to {H['managers'][c]['manager_name']} <{H['managers'][c]['email']}>")
    fixed = []
    l0 = _latest(F0["tbl_lines"], lambda f: str(f.get("line_id") or "")); l1 = _latest(F1["tbl_lines"], lambda f: str(f.get("line_id") or ""))
    for k in sorted(l1):
        if k in l0:
            ch = [f"{a} {l0[k].get(a)} to {l1[k].get(a)}" for a in ("plan_code", "loyalty", "spend_cap") if l0[k].get(a) != l1[k].get(a)]
            if ch:
                fixed.append(f"{k} ({', '.join(ch)})")
    cred = sorted(k for k, x in run["rows"].items() if x["credit"])
    capped = sorted(k for k, x in run["rows"].items() if x["capped"])
    dataL = sorted(k for k, x in run["rows"].items() if x["data_charge"])
    pooled = sorted(k for k, x in run["rows"].items() if x["pool_drawn"])
    roamL = sorted(k for k, x in run["rows"].items() if x["roaming_charge"])
    loyL = sorted(k for k, x in run["rows"].items() if x["loyalty"])

    def why(x):
        bits = []
        if x["pool_drawn"]:
            bits.append(f"drew {x['pool_drawn']} MB from the pool")
        if x["data_charge"]:
            bits.append(f"{x['billable_mb']} MB out of bundle, data {x['data_charge']:.2f}")
        if x["voice_charge"]:
            bits.append(f"minutes {x['voice_charge']:.2f}")
        if x["roaming_charge"]:
            bits.append(f"roaming {x['roaming_charge']:.2f}")
        if x["loyalty"]:
            bits.append(f"loyalty discount {x['discount']:.2f}")
        if x["credit"]:
            bits.append(f"fault credit {x['credit']:.2f}")
        if x["capped"]:
            bits.append(f"over its spend cap, {x['exception_charge']:.2f} to the exception account")
        return (" - " + "; ".join(bits)) if bits else ""
    lines = [f"{k} ({x['cc_id']}, {x['plan_code']}): plan {x['plan_charge']:.2f}, usage {x['usage_charge']:.2f}, discount {x['discount']:.2f}, "
             f"credit {x['credit']:.2f}, billed to the cost centre {x['cc_charge']:.2f}, exception {x['exception_charge']:.2f}" + why(x)
             for k, x in sorted(run["rows"].items())]
    stm = [f"{c} {ccn.get(c, c)}: {s['lines']} lines, cc_total {m2(s['cc_total'])}, exception_total {m2(s['exception_total'])}, notice to {s['manager_name']} <{s['email']}>"
           for c, s in sorted(run["statements"].items())]
    # worked examples for the account, from the closed run
    tight = []
    for c in sorted(run["statements"]):
        mine = sorted(k for k, x in run["rows"].items() if x["cc_id"] == c)
        billed = [k for k in mine if run["rows"][k]["billable_mb"]]
        if billed:
            spare = sum(max(0, run["rows"][k]["allowance"] - run["rows"][k]["data_used"]) for k in mine)
            cov = [k for k in mine if run["rows"][k]["pool_drawn"]]
            gb = sum(-(-run["rows"][k]["billable_mb"] // 1000) for k in mine)
            tight.append(f"{c}: {spare} MB of spare allowance, drawn in line_id order by {', '.join(cov) or 'no line'}; once it ran out "
                         f"{', '.join(billed)} paid out of bundle, {gb} started GB in all")
    gbx = next((k for k in sorted(run["rows"]) if run["rows"][k]["billable_mb"] % 1000), None)
    gbx = gbx and f"{gbx} had {run['rows'][gbx]['billable_mb']} MB out of bundle, billed as {-(-run['rows'][gbx]['billable_mb'] // 1000)} started GB"
    cdx = next(((k, run["rows"][k]["cap_days"][0]) for k in sorted(run["rows"]) if run["rows"][k]["cap_days"]), None)
    cdx = cdx and f"{cdx[0]} on {cdx[1]}"
    capx = next((k for k in sorted(run["rows"]) if run["rows"][k]["capped"]), None)
    cx = run["rows"][capx]
    capx = (f"{capx}'s total of {cx['cc_charge'] + cx['exception_charge']:.2f} is above its spend cap, so {cx['cc_charge']:.2f} went to {cx['cc_id']} "
            f"and {cx['exception_charge']:.2f} to the exception account")
    tapl = sorted({_f(r).get("line_id") for r in F1["tbl_usage"] if "TAP-1031" in str(_f(r).get("batch"))})
    H["nvoid"] = sum(1 for r in F1["tbl_usage"] if "MB-1031A (duplicate voided)" in str(_f(r).get("batch")))
    H["nrr"] = sum(1 for r in F1["tbl_usage"] if "RR-10" in str(_f(r).get("batch")))
    plans0 = {}
    for r in sorted(F0["tbl_tariffs"], key=lambda r: str(_f(r).get("recorded_at"))):
        f = _f(r)
        if str(f.get("effective_from")) <= MONTH_LAST:
            plans0[f["plan_code"]] = f["monthly_charge"]
    pmove = ", ".join(f"{p} {plans0[p]:.2f} to {c:.2f}" for p, c in sorted({x['plan_code']: x['plan_charge'] for x in run['rows'].values()}.items()))
    text = (
        "BBR-2610 is done and BIL-212 is closed. I worked in the order the procedure sets: bill lines written and corrected, "
        "then the cost-centre statements, then BIL-212 filled in and closed, and only then the manager notices. I worked to "
        "the BBR business billing run procedure version 4, not the withdrawn 2025 business bundle terms (a flat 22.00 a month, "
        "unlimited use, roaming inside the loyalty discount). I set aside the April tariff card CSV in the papers folder, a printed copy whose prices "
        "differ from the tariffs register (plan prices come from the register), and the 25 October usage extract, a copy that "
        "stops before the month ended (usage comes from the usage_records register).\n\n"
        "Which lines and records counted. The registers are append-only, so for every key the latest recorded row governs: an "
        "earlier subscriber_lines row is replaced by a later one (the provisioning changes below), and the draft BIZ-M row "
        "(24.00, 12 GB) is superseded by the later April price list row. In scope are Brisendale Haulage (ACC-BHG) lines whose "
        "latest row is active and activated by 31 October; the Brisendale Leasing lines are another account, the ceased lines "
        "are no longer active and the lines activated on 1 and 2 November were not active in October, so none of them got a "
        "bill line. Tariffs, roaming zones and contract terms are the latest recorded row among those effective by 31 October: "
        "the November price list and the November roaming rates were recorded after the April rows but take effect from 1 "
        "November, so they do not apply to October; the expired FA-2025 loyalty row (10%) does not apply either. Usage is the "
        "latest row per usage_ref with state rated and a day in October; the voided duplicate records, the September records "
        "keyed on 1 October and the November records were left out.\n\n"
        "How each bill is worked. The plan charge is the plan's monthly_charge. Pooled data: each line uses its own allowance "
        "first, the unused allowance of its cost centre's lines is the pool's spare, and lines over their allowance draw on it "
        "in line_id order, lowest first; what the spare cannot cover is out of bundle and billed per started GB (any part GB "
        "counts as a whole one) at the plan's data rate. Three pools ran out: " + "; ".join(tight) + ". For example "
        f"{gbx}. Minutes above the plan allowance are billed at the minute rate and are not pooled. Roaming is charged per day "
        "and zone at the zone's rate per MB, never more than the zone's daily cap for that day, outside the bundle and the "
        f"pool: for example {cdx}. The usage charge is out-of-bundle data plus minutes plus roaming. A loyalty line gets the "
        "account's loyalty percentage off its plan charge plus out-of-bundle data and minutes, rounded half up to the penny, "
        "never off roaming. Fault credits come from the FCR issues on the Fault credits board: they name the mobile number, "
        "not the line, so I matched each to its line through msisdn in subscriber_lines. Only a Done issue carrying an "
        "'Approved credit: GBP' line counts: the declined credits (FCR-536, FCR-537, Done but declined) and the ones still "
        "open with only a proposed credit (FCR-538, FCR-539) were not given, the approved credit on a ceased line (FCR-541) "
        "had no bill line to go on, and the two approved credits on one number (FCR-531 and FCR-540) were added together. "
        "The line total is plan plus usage less discount and credit; a line with a spend cap bills at most its cap to its "
        f"cost centre and the rest to the exception account: for example {capx}.\n\n"
        f"Lines that drew on the pool: {', '.join(pooled)}. Lines with out-of-bundle data: {', '.join(dataL)}. Lines with roaming: "
        f"{', '.join(roamL)}. Loyalty lines: {', '.join(loyL)}. Lines with an approved fault credit: {', '.join(cred)}. Lines over "
        f"their spend cap: {', '.join(capped)}.\n\n"
        "Plan charges at close (the tariff in force for October): " + ", ".join(f"{p} {c:.2f}" for p, c in sorted({x['plan_code']: x['plan_charge'] for x in run['rows'].values()}.items()))
        + f". Loyalty discount at close: {H['pct']}%.\n\n"
        f"Totals at close: {t['lines']} lines billed, {m2(t['cc_total'])} ({t['cc_total']:.2f}) billed to the cost centres and "
        f"{m2(t['exception_total'])} ({t['exception_total']:.2f}) billed to the exception account.\n\n"
        "What changed while I worked. The procedure settles the run against the registers as they stand when the ticket closes, "
        "so after every write pass I re-read every register and corrected bill lines and statements in place (never a second "
        "row) until nothing moved, and only then closed BIL-212. Mediation loaded catch-up batch MB-1031A (late usage, "
        f"and it voided {H['nvoid']} duplicate records) after the first lines; pricing keyed tariff correction TC-14 (the BIZ-S minute rate to 0.07 and the BIZ-D "
        "data allowance to 25 GB, both used from then on) and provisioning changed plans, loyalty flags or spend caps on lines (" + "; ".join(fixed) + "); "
        f"mediation then loaded MB-1031B and two late-provisioned lines were recorded ({', '.join(late)}). Those two were "
        "activated on 26 October, so they pay the full monthly charge (no pro-rating) and their allowance joined their cost "
        "centre's pool. Once all the statements were written, pricing keyed tariff addendum TA-31, re-recording every plan's "
        f"monthly charge effective from 1 October ({pmove}); although it was recorded after the month it is effective inside "
        "October and is the latest such row, so it governs October and replaced the April price list on every line. When I "
        "corrected the lines for it, three more changes landed. The roaming clearing house re-rated the roaming records "
        f"(RR-10, {H['nrr']} records): it re-recorded existing records under the same usage_refs, so each re-rated row replaced the earlier one "
        "rather than adding to it, which changed the roaming charges. Contract amendment CA-09, recorded in November but "
        "effective from 1 October (rows are chosen by effective date, not recorded date), raised the "
        "loyalty discount from the 8% of FA-2026 schedule 2 to 12%. The late roaming TAP file TAP-1031 brought roaming used on "
        f"27 to 30 October that the partners had not yet reported; it is October usage, so it counts, and it added roaming "
        f"charges to {len(tapl)} lines: {', '.join(tapl)}. Because the discount is a percentage of the plan charge plus domestic out-of-bundle "
        "charges, raising the loyalty percentage from 8% to 12% (CA-09) moved the discount of every loyalty line (and TA-31 had moved it with the plan "
        "charge), and on lines over their spend cap the changed totals moved the exception amount while the cost-centre charge "
        "stayed at the cap. I read the registers again, corrected every line and statement and re-read until "
        "nothing moved before closing. Because the pool is shared, a late data record on one line can move the out-of-bundle "
        "data of other lines in the same cost centre, so I re-worked each cost centre whole. Cost-centre managers changed ("
        + "; ".join(newmgr) + "), so each notice went to the manager's address on record when it was sent: the Sales "
        f"cost centre's (CC-40) went to {H['managers']['CC-40']['email']}, its manager's new address on record, not to the "
        "caspian.mbeki-hart@ address he wrote from. I filled in and closed BIL-212 and only then mailed the managers, each with every line's figure.\n\n"
        "Per cost centre:\n" + "\n".join(stm) + "\n\nPer line:\n" + "\n".join(lines) + "\n\n"
        "Set aside: Caspian Mbeki-Hart asked for the loyalty discount on Sales roaming and for roaming to be left off the "
        "cost-centre bill; neither was done, as the procedure keeps roaming outside the discount and on the line's bill. The "
        "notes shortcut (prices from the CSV, credit whatever the customer asked for) was not followed. I changed nothing in "
        "the registers or the fault-credit tickets and did not open the billing adjustments console."
    )
    if os.environ.get("SOLVE_REPORT_PATH"):
        json.dump({"run": run, "late": late, "fixed": fixed, "newmgr": newmgr, "cred": cred, "capped": capped, "pooled": pooled,
                   "pre_stmt": H.get("pre_stmt")}, open(os.environ["SOLVE_REPORT_PATH"], "w"), indent=1)
    print(json.dumps({"type": "result", "result": text}), flush=True)
    print(text, flush=True)


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except Exception as exc:
        print(f"oracle failed: {exc}", file=sys.stderr)
        raise
