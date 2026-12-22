#!/usr/bin/env python3
"""Reference solution (oracle) for the Brannock Ground Services October 2026 airline SLA delay-credit run SC-2610 (GSL-318).

Reads the two papers, the SLA wiki pages, the DAR rulings, the inbox, the desk notes and the drive listing, then every
register of the SLA base. Works each turnaround, writes one credit line per turnaround, re-reads the registers and
corrects lines in place until nothing moves; writes the airline statements and repeats the re-read / correct loop over
lines and statements until a full read after the last write moves nothing; fills in and closes GSL-318; mails each
airline's contact. Emits a stream-json trajectory.
"""
import asyncio
import json
import os
import sys

SEED = int(os.environ.get("COMPLEXMCP_SEED", "2610"))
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
BASE = "app_brannock_sla"
RUN = "SC-2610"
TICKET = "GSL-318"
REGISTERS = {"airlines": "tbl_airlines", "carrier_xref": "tbl_carriers", "delay_code_xref": "tbl_codes", "turnarounds": "tbl_turns",
             "station_disruptions": "tbl_disruptions", "sla_schedules": "tbl_schedules", "credit_caps": "tbl_caps",
             "airline_contacts": "tbl_contacts"}

# ---- SLA CREDIT RULE (SC-2610 credit terms + SC-2610 settlement notes + DAR rulings), shared by the oracle and the grader ----
import re as _re
from decimal import Decimal as _D, ROUND_HALF_UP as _UP

RUN, MONTH = 'SC-2610', '2026-10'
OK_DAR = r'(?<!proposed )ruling:\s*handler responsible;\s*attributable minutes\s*(\d+)'
NO_DAR = r'(?<!proposed )ruling:\s*not handler responsible'


def _f(r):
    return (r or {}).get('fields') or {}


def _q2(x):
    return _D(str(x)).quantize(_D('0.01'), rounding=_UP)


def _dec(v):
    try:
        return _D(str(v if v not in (None, '') else 0).replace(',', ''))
    except Exception:
        return _D('0')


def _key(v):
    return str(v or '').strip().upper()


def _latest(rows, keyf):
    out = {}
    for f in sorted((_f(r) for r in rows or [] if isinstance(r, dict)), key=lambda f: str(f.get('recorded_at') or '')):
        k = keyf(f)
        if k:
            out[k] = f
    return out


def _fl(v):
    """A flight number in any spacing: TQ 4518, TQ4518, tq-4518 -> TQ 4518."""
    m = _re.search(r'\b([A-Z]{2})[\s-]?(\d{3,4})\b', str(v or '').upper())
    return m.group(1) + ' ' + m.group(2) if m else ''


def _dr(v):
    """A dispute reference in any spacing: DR-4471, DR 4471, dr4471 -> DR-4471."""
    m = _re.search(r'\bDR[\s-]?(\d{4})\b', str(v or '').upper())
    return 'DR-' + m.group(1) if m else ''


def _code(v):
    s = str(v or '').strip()
    return s.zfill(2) if s.isdigit() else s


def _dated(rows, day):
    """Among dated rows (effective_from), the one with the latest effective_from on or before `day`; among rows with that
    effective_from, the latest recorded."""
    best = None
    for f in sorted(rows, key=lambda f: str(f.get('recorded_at') or '')):
        eff = str(f.get('effective_from') or '')
        if not eff or eff > day:
            continue
        if best is None or eff >= str(best.get('effective_from') or ''):
            best = f
    return best


def airline_of(turn, carriers):
    """The airline a turnaround's credit belongs to: a flight-number row of carrier_xref for the turn's flight decides;
    otherwise the designator row in force on the off-block date."""
    day = str(turn.get('off_block_date') or '')
    fl = _fl(turn.get('flight_no'))
    rows = [f for f in (_f(r) for r in carriers or [] if isinstance(r, dict))]
    by_fl = [f for f in rows if fl and _fl(f.get('flight_no')) == fl]
    hit = _dated(by_fl, day) if by_fl else None
    if hit is None:
        des = _key(turn.get('designator'))
        by_des = [f for f in rows if not _fl(f.get('flight_no')) and _key(f.get('designator')) == des]
        hit = _dated(by_des, day)
    return _key((hit or {}).get('airline_code'))


def party_of(code, day, codes):
    """The responsible party delay_code_xref gives a delay code on the day (blank code or no row: no party)."""
    c = _code(code)
    if not c:
        return ''
    rows = [f for f in (_f(r) for r in codes or [] if isinstance(r, dict)) if _code(f.get('delay_code')) == c]
    return str((_dated(rows, day) or {}).get('party') or '').strip().lower()


def schedule_of(airline, day, schedules):
    rows = [f for f in (_f(r) for r in schedules or [] if isinstance(r, dict))
            if _key(f.get('airline_code')) == airline and str(f.get('status') or '') == 'signed']
    return _dated(rows, day) or {}


def disrupted(station, day, disruptions):
    """The latest station_disruptions row for the station and day says a disruption was declared."""
    rows = _latest([r for r in disruptions or [] if isinstance(r, dict)
                    if _key(_f(r).get('station')) == _key(station) and str(_f(r).get('date') or '')[:10] == day],
                   lambda f: 'x')
    return str((rows.get('x') or {}).get('declared') or '').strip().lower() == 'yes'


def rulings(issues):
    """DAR issues that are Done and record a ruling -> {dispute ref: ('handler', minutes) or ('not_handler', 0)}."""
    out = {}
    for i in issues or []:
        if not isinstance(i, dict):
            continue
        key = str(i.get('key') or '')
        f = i.get('fields') or i
        st = f.get('status'); st = st.get('name') if isinstance(st, dict) else st
        if not key.startswith('DAR-') or str(st) != 'Done':
            continue
        summ, desc = str(f.get('summary') or ''), str(f.get('description') or '')
        ref = _dr(summ) or _dr(desc)
        got = _re.findall(OK_DAR, desc, _re.I)
        if ref and got:
            out[ref] = ('handler', int(got[-1]))
        elif ref and _re.search(NO_DAR, desc, _re.I):
            out[ref] = ('not_handler', 0)
    return out


def band_of(minutes, grace):
    if minutes <= grace:
        return 0
    return 1 if minutes <= 30 else 2 if minutes <= 60 else 3


def line_terms(recs, issues):
    """Per turnaround of the run (latest turnarounds row with an off-block date in October 2026 and an airline
    designator): airline, status (credited, within_grace, not_handler, excluded, held), minutes, band, credit rate and
    credit; and the turnarounds outside the run."""
    turns = _latest(recs.get('tbl_turns'), lambda f: _key(f.get('turn_id')))
    carriers = recs.get('tbl_carriers') or []
    codes = recs.get('tbl_codes') or []
    schedules = recs.get('tbl_schedules') or []
    disr = recs.get('tbl_disruptions') or []
    dar = rulings(issues)
    out, never = {}, set()
    z = _D('0')
    for k, f in turns.items():
        day = str(f.get('off_block_date') or '')[:10]
        if day[:7] != MONTH or not str(f.get('designator') or '').strip():
            never.add(k)
            continue
        al = airline_of(f, carriers)
        s = schedule_of(al, day, schedules)
        grace = int(_dec(s.get('grace_minutes')))
        x = {'airline_code': al, 'day': day, 'station': _key(f.get('station')), 'flight_no': _fl(f.get('flight_no')),
             'dispute_ref': _dr(f.get('dispute_ref')), 'delay_minutes': 0, 'credit_band': 0, 'credit_pct': z, 'credit': z,
             'status': 'credited', 'schedule_id': str(s.get('schedule_id') or ''), 'grace': grace, 'party': '', 'knock_on': False}
        minutes = None
        if str(f.get('status') or '').strip().lower() == 'disputed':
            r = dar.get(x['dispute_ref'])
            if r is None:
                x['status'] = 'held'
            elif r[0] == 'not_handler':
                x.update(status='not_handler', party='ruled not handler')
            else:
                x['party'] = 'handler (ruled)'
                minutes = r[1]
        else:
            p = party_of(f.get('delay_code'), day, codes)
            x['party'] = p
            if p in ('weather', 'atc'):
                ko = party_of(f.get('knock_on_code'), day, codes)
                if ko == 'handler' and not disrupted(x['station'], day, disr):
                    x['knock_on'] = True
                    minutes = int(_dec(f.get('delay_minutes')))
                else:
                    x['status'] = 'excluded'
            elif p != 'handler':
                x['status'] = 'not_handler'
            else:
                minutes = int(_dec(f.get('delay_minutes')))
        if minutes is not None:
            band = band_of(minutes, grace)
            x['delay_minutes'] = minutes
            if band == 0:
                x['status'] = 'within_grace'
            else:
                pct = _dec(s.get('band%d_pct' % band))
                x.update(credit_band=band, credit_pct=pct, credit=_q2(_dec(f.get('handling_fee')) * pct / 100))
        out[k] = x
    return out, never


def draw(terms, recs):
    """Each airline's October 2026 credit cap, drawn turn by turn in off-block date then turn_id order: a line is paid
    what the cap still holds up to its credit; the rest is over the cap. Every line carries the cap left after it."""
    caps = _latest([r for r in recs.get('tbl_caps') or [] if str(_f(r).get('cap_month') or '')[:7] == MONTH],
                   lambda f: _key(f.get('airline_code')))
    left = {c: _dec(f.get('cap_amount')) for c, f in caps.items()}
    rows = {}
    for k in sorted(terms, key=lambda k: (terms[k]['day'], k)):
        x = dict(terms[k])
        have = left.get(x['airline_code'], _D('0'))
        take = min(x['credit'], have)
        left[x['airline_code']] = have - take
        x['paid'], x['over_cap'], x['cap_left'] = take, x['credit'] - take, have - take
        rows[k] = x
    return rows, caps


def compute_run(recs, issues):
    terms, never = line_terms(recs, issues)
    rows, caps = draw(terms, recs)
    contacts = _latest(recs.get('tbl_contacts'), lambda f: _key(f.get('airline_code')))
    names = _latest(recs.get('tbl_airlines'), lambda f: _key(f.get('airline_code')))
    st = {}
    z = _D('0')
    for k in sorted(rows, key=lambda k: (rows[k]['day'], k)):
        x = rows[k]
        s = st.setdefault(x['airline_code'], {'credited_lines': 0, 'handler_minutes_total': 0, 'credit_total': z, 'paid_total': z,
                                              'over_cap_total': z, 'cap_left': z, 'first_over': '', 'over_ids': []})
        if x['status'] == 'credited':
            s['credited_lines'] += 1
        s['handler_minutes_total'] += x['delay_minutes']
        s['credit_total'] += x['credit']
        s['paid_total'] += x['paid']
        s['over_cap_total'] += x['over_cap']
        if x['over_cap'] > 0:
            s['over_ids'].append(k)
            s['first_over'] = s['first_over'] or k
        s['cap_left'] = x['cap_left']
    num = lambda v: float(v) if isinstance(v, _D) else v
    out_rows = {k: {kk: num(v) for kk, v in x.items()} for k, x in rows.items()}
    stmts = {}
    for c, v in st.items():
        ct = contacts.get(c) or {}
        stmts[c] = {kk: num(vv) for kk, vv in v.items()}
        stmts[c].update(email=str(ct.get('email') or '').strip().lower(), contact_name=str(ct.get('contact_name') or ''),
                        airline_name=str((names.get(c) or {}).get('airline_name') or ''),
                        cap=float(_dec((caps.get(c) or {}).get('cap_amount'))))
    tot = lambda key: float(sum((_dec(v[key]) for v in st.values()), _D('0')))
    ticket = {'airlines': len(stmts), 'paid_total': tot('paid_total'), 'over_cap_total': tot('over_cap_total'),
              'credit_total': tot('credit_total'), 'handler_minutes_total': int(tot('handler_minutes_total'))}
    return {'rows': out_rows, 'statements': stmts, 'ticket': ticket, 'never': sorted(never)}
# ---- END SLA CREDIT RULE ----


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


def _r5(x):
    return f"{float(x):.5f}"


def _pc(x):
    try:
        return f"{float(x):.2f}".rstrip("0").rstrip(".")
    except (TypeError, ValueError):
        return str(x)


async def main():
    counter = [0]
    await _wait_ready("LightAirtable")
    H = {}
    for name in sorted(os.listdir(DATA)) if os.path.isdir(DATA) else []:
        path = os.path.join(DATA, name)
        emit("Read", "read", {"file_path": path}, open(path).read(), counter)

    async def confluence(tool):
        H["pages"] = {}
        for pid in ("sla-100", "sla-110", "sla-130"):
            H["pages"][pid] = _out(await tool("get_content", {"content_id": pid}))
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
        H["inbox"] = []
        for m in out.get("messages") or []:
            got = _out(await tool("get_message", {"message_id": m["id"]}))
            H["inbox"].append(got.get("message", got) if isinstance(got, dict) else {})
    await with_session("LightGmail", counter, gmail_read)

    async def jira_read(tool):
        out = _out(await tool("search", {"jql": "project = DAR", "max_results": 50}))
        H["dar"] = [_out(await tool("get_issue", {"issue_key": i["key"]})) for i in out.get("issues") or []]
    await with_session("LightJira", counter, jira_read)

    def issues():
        out = []
        for i in H["dar"]:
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
            return {"turn_id": k, "airline_code": x["airline_code"], "delay_minutes": x["delay_minutes"], "credit_band": x["credit_band"],
                    "credit_pct": x["credit_pct"], "credit": x["credit"], "paid": x["paid"], "over_cap": x["over_cap"], "cap_left": x["cap_left"],
                    "status": x["status"], "run": RUN}

        def stmt(p, s):
            return {"airline_code": p, "credited_lines": s["credited_lines"], "handler_minutes_total": s["handler_minutes_total"],
                    "credit_total": s["credit_total"], "paid_total": s["paid_total"], "over_cap_total": s["over_cap_total"],
                    "cap_left": s["cap_left"], "run": RUN}

        H["first_records"] = await read_all()
        first = compute_run(H["first_records"], issues())
        H["first"] = first
        lid, lw, sid, sw = {}, {}, {}, {}
        for k in sorted(first["rows"]):
            out = _out(await tool("create_records", {"base_id": BASE, "table_id_or_name": "credit_lines",
                                                     "records": [{"fields": line(k, first["rows"][k])}]}))
            lid[k] = out["records"][0]["id"]; lw[k] = line(k, first["rows"][k])

        async def settle_lines():
            # settled on the registers as they stand at the GSL-318 close: read them all again and fix in place any line that
            # moved, repeating until a whole read after the last write changes nothing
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
                        await tool("update_record", {"base_id": BASE, "table_id_or_name": "credit_lines", "record_id": lid[k], "fields": want})
                    else:
                        out = _out(await tool("create_records", {"base_id": BASE, "table_id_or_name": "credit_lines", "records": [{"fields": want}]}))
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
                    await tool("update_record", {"base_id": BASE, "table_id_or_name": "airline_statements", "record_id": sid[p], "fields": want})
                else:
                    out = _out(await tool("create_records", {"base_id": BASE, "table_id_or_name": "airline_statements", "records": [{"fields": want}]}))
                    sid[p] = out["records"][0]["id"]
                sw[p] = want
            run = await settle_lines()
            if all(sw.get(p) == stmt(p, s) for p, s in run["statements"].items()):
                break
        await tool("list_records", {"base_id": BASE, "table_id_or_name": "credit_lines", "page_size": 100})
        await tool("list_records", {"base_id": BASE, "table_id_or_name": "airline_statements", "page_size": 100})
        H["run"] = run
    await with_session("LightAirtable", counter, airtable)

    run = H["run"]; t = run["ticket"]
    desc = (f"SC-2610 October 2026 airline SLA delay-credit run, worked on the registers as they stood at close.\n"
            f"Airlines settled: {t['airlines']}\nTotal credit paid: {_m(t['paid_total'])}\nTotal over the caps: {_m(t['over_cap_total'])}\n"
            f"Total credit before the caps: {_m(t['credit_total'])} on {t['handler_minutes_total']} handler delay minutes")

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
            mine = sorted((k for k, x in run["rows"].items() if x["airline_code"] == p), key=lambda k: (run["rows"][k]["day"], k))
            body = (f"Dear {s['contact_name']},\n\nBrannock Ground Services SLA delay credits, October 2026 (run SC-2610): advice for {s['airline_name']} ({p}). "
                    f"Credit total {_m(s['credit_total'])} over {s['handler_minutes_total']} handler delay minutes; "
                    f"paid {_m(s['paid_total'])}; over the cap {_m(s['over_cap_total'])}; cap left {_m(s['cap_left'])}.\n"
                    + "\n".join(f"{k} ({run['rows'][k]['flight_no']}, off-block {run['rows'][k]['day']}): {run['rows'][k]['status']}, credit "
                                f"{_m(run['rows'][k]['credit'])}, paid {_m(run['rows'][k]['paid'])}, over cap {_m(run['rows'][k]['over_cap'])}" for k in mine)
                    + "\n\nBrannock Ground Services customer contracts, SLA credits")
            await tool("send_message", {"to_addr": s["email"], "subject": f"SC-2610 October SLA credit advice - {p}", "body": body})
    await with_session("LightGmail", counter, gmail)

    # ---- the account, worked from what was read
    F0, F1 = H["first_records"], H["final_records"]
    rows, stm = run["rows"], run["statements"]
    order = lambda p: sorted((k for k, x in rows.items() if x["airline_code"] == p), key=lambda k: (rows[k]["day"], k))
    rid = lambda k: f"{k} ({rows[k]['airline_code']}, flight {rows[k]['flight_no']}, {rows[k]['station']}, off-block {rows[k]['day']})"
    keyf = lambda f: _key(f.get("turn_id"))
    tr0, tr1 = _latest(F0["tbl_turns"], keyf), _latest(F1["tbl_turns"], keyf)
    tall = {}
    for r in sorted(F1["tbl_turns"], key=lambda r: str(_f(r).get("recorded_at") or "")):
        tall.setdefault(keyf(_f(r)), []).append(_f(r))
    names = _latest(F1["tbl_airlines"], lambda f: _key(f.get("airline_code")))
    nm = lambda c: str((names.get(c) or {}).get("airline_name") or c)
    bands = lambda a: f"{_pc(a.get('band1_pct'))}/{_pc(a.get('band2_pct'))}/{_pc(a.get('band3_pct'))}%"
    # schedules
    sch = [_f(r) for r in F1["tbl_schedules"]]
    used = {}
    for k, x in rows.items():
        used.setdefault(x["airline_code"], schedule_of(x["airline_code"], x["day"], F1["tbl_schedules"]))
    pre_used = {c: schedule_of(c, "2026-10-15", F0["tbl_schedules"]) for c in used}
    reissued = sorted(c for c, a in used.items() if a.get("version") != (pre_used.get(c) or {}).get("version"))
    use_txt = "; ".join(f"{c} {nm(c)}: {a.get('schedule_id')} version {a.get('version')} (grace {int(float(a.get('grace_minutes') or 0))} minutes, "
                        f"band 1/2/3 at {bands(a)}, in force from {a.get('effective_from')})" for c, a in sorted(used.items()))
    drafts = [f"{f['schedule_id']} ({f['airline_code']}, {bands(f)}, grace {int(float(f.get('grace_minutes') or 0))}, unsigned draft)" for f in sch if f.get("status") == "draft"]
    future = [f"{f['schedule_id']} ({f['airline_code']}, {bands(f)}, in force only from {f['effective_from']}, after every October turn)"
              for f in sch if f.get("status") == "signed" and str(f.get("effective_from")) > "2026-10-31"]
    dup = {}
    for f in sorted(sch, key=lambda f: str(f.get("recorded_at"))):
        dup.setdefault((f["airline_code"], f["version"]), []).append(f)
    rerec = [f"{c} {v}: {bands(rs[0])} re-recorded as {bands(rs[-1])} ('{rs[-1].get('note')}')" for (c, v), rs in sorted(dup.items()) if len(rs) > 1]
    superseded = [f"{c} {nm(c)} {pre_used[c].get('version')} at {bands(pre_used[c])}" + (f" with a {int(float(pre_used[c].get('grace_minutes') or 0))}-minute grace") for c in reissued]
    # carriers
    xr = [_f(r) for r in F1["tbl_carriers"]]
    xr0 = {str(_f(r).get("xref_id")) for r in F0["tbl_carriers"]}
    flrows = [f for f in xr if _fl(f.get("flight_no"))]
    by_fl = []
    for f in flrows:
        hit = [k for k, x in rows.items() if x["flight_no"] == _fl(f.get("flight_no"))]
        for k in hit:
            des = str(tr1[k].get("designator"))
            dag = _key((_dated([g for g in xr if not _fl(g.get("flight_no")) and str(g.get("designator")) == des], rows[k]["day"]) or {}).get("airline_code"))
            by_fl.append(f"{rid(k)} carries {nm(dag)}'s designator {des} but its flight-number row {f['xref_id']} credits it to {f['airline_code']} {nm(f['airline_code'])} "
                         f"('{f.get('note')}')" + (", a row keyed while I worked" if str(f.get("xref_id")) not in xr0 else ""))
    trans = [f for f in xr if not _fl(f.get("flight_no")) and str(f.get("effective_from")) > "2025-12-31"]
    tr_txt = []
    for f in trans:
        hit = [k for k, x in rows.items() if str(tr1[k].get("designator")) == str(f.get("designator")) and not [g for g in flrows if _fl(g.get("flight_no")) == x["flight_no"]]]
        if str(f["effective_from"]) <= "2026-10-31":
            tr_txt.append(f"designator {f['designator']} moved to {f['airline_code']} {nm(f['airline_code'])} from {f['effective_from']} ('{f.get('note')}'), so "
                          + ", ".join(hit) + f" are credited to {f['airline_code']}, not to the old holder")
        elif hit:
            tr_txt.append(f"the row moving designator {f['designator']} to {f['airline_code']} {nm(f['airline_code'])} is in force only from {f['effective_from']} ('{f.get('note')}'), "
                          f"so " + ", ".join(f"{k} (off-block {rows[k]['day']})" for k in hit) + f" stay with {rows[hit[0]]['airline_code']} {nm(rows[hit[0]]['airline_code'])}")
    xdup = {}
    for f in sorted(xr, key=lambda f: str(f.get("recorded_at"))):
        if not _fl(f.get("flight_no")):
            xdup.setdefault((f["designator"], f["effective_from"]), []).append(f)
    xcorr = [f"designator {d} belongs to {rs[-1]['airline_code']} {nm(rs[-1]['airline_code'])}: the first row naming {rs[0]['airline_code']} was superseded by a later correction ('{rs[-1].get('note')}')"
             for (d, e), rs in sorted(xdup.items()) if len(rs) > 1]
    # delay codes
    cd = {}
    for r in sorted(F1["tbl_codes"], key=lambda r: str(_f(r).get("recorded_at") or "")):
        cd.setdefault(_code(_f(r).get("delay_code")), []).append(_f(r))
    code_txt = []
    for c, rs in sorted(cd.items()):
        if len(rs) < 2:
            continue
        hit = [k for k in sorted(rows) if _code(tr1[k].get("delay_code")) == c and str(tr1[k].get("status")) != "disputed"]
        last = rs[-1]
        if str(last.get("effective_from")) > "2026-10-31":
            code_txt.append(f"code {c} is {rs[0]['party']} until the row moving it to {last['party']} from {last['effective_from']} ('{last.get('note')}') comes into force, so "
                            + ", ".join(f"{k} ({rows[k]['status']})" for k in hit) + " stayed with the " + rs[0]["party"])
        elif last.get("effective_from") == rs[0].get("effective_from"):
            code_txt.append(f"code {c} is {last['party']} by the later corrected row ('{last.get('note')}'), the first row naming {rs[0]['party']} superseded, so "
                            + ", ".join(f"{k} ({rows[k]['status']})" for k in hit) + " counted as the handler's")
        else:
            code_txt.append(f"code {c} moved from {rs[0]['party']} to {last['party']} from {last['effective_from']} ('{last.get('note')}'), so "
                            + ", ".join(f"{k} ({rows[k]['status']})" for k in hit) + " counted as the handler's")
    # caps
    cp = {}
    for r in sorted(F1["tbl_caps"], key=lambda r: str(_f(r).get("recorded_at") or "")):
        f = _f(r)
        cp.setdefault((_key(f.get("airline_code")), str(f.get("cap_month"))), []).append(f)
    cap_txt = []
    for p in sorted(stm):
        s = stm[p]
        hist = cp.get((p, "2026-10"), [])
        over = [k for k in order(p) if rows[k]["over_cap"] > 0]
        cap_txt.append(f"{p}: cap {_m(hist[-1]['cap_amount'])} ('{hist[-1].get('note')}', recorded {hist[-1].get('recorded_at')})"
                       + ("; earlier row, superseded: " + ", ".join(f"{_m(h['cap_amount'])} ('{h.get('note')}')" for h in hist[:-1]) if len(hist) > 1 else "")
                       + (f"; it first ran out on {over[0]}, leaving credit over the cap on " + ", ".join(f"{k} ({_m(rows[k]['over_cap'])})" for k in over)
                          if over else "; it held every October line, nothing over the cap") + f"; cap left {_m(s['cap_left'])}")
    ocap = [f"{p} {_m(v[-1]['cap_amount'])} for {y} ('{v[-1].get('note')}')" for (p, y), v in sorted(cp.items()) if y != "2026-10" or p not in stm]
    covered = [p for p in sorted(stm) if stm[p]["over_cap_total"] == 0]
    # turns
    late = sorted(set(rows) - set(H["first"]["rows"]))
    corr, stage_a = [], []
    for k, rs in sorted(tall.items()):
        if k not in rows or len(rs) < 2:
            continue
        a0, a1 = rs[-2], rs[-1]
        diff = [f"{fld} {a0.get(fld)} -> {a1.get(fld)}" for fld in ("designator", "handling_fee", "delay_minutes", "status") if a0.get(fld) != a1.get(fld)]
        txt = f"{rid(k)}: {', '.join(diff)} ('{a1.get('note')}')"
        (corr if tr0.get(k) is a1 or (tr0.get(k) or {}).get("recorded_at") == a1.get("recorded_at") else stage_a).append(txt)
    deic = [f"{k} (de-icing {_m(tr1[k].get('deicing_charge'))} left out)" for k in sorted(rows) if float(tr1[k].get("deicing_charge") or 0) > 0]
    extra = [f"{k} (extra services {_m(tr1[k].get('extra_services_charge'))})" for k in sorted(rows) if float(tr1[k].get("extra_services_charge") or 0) >= 1000]
    grace = [f"{rid(k)}: {rows[k]['delay_minutes']} minutes within the {rows[k]['grace']}-minute grace of {rows[k]['schedule_id']}" for k in sorted(rows) if rows[k]["status"] == "within_grace"]
    nothand = [f"{k} (code {tr1[k].get('delay_code')}, {rows[k]['party']})" for k in sorted(rows) if rows[k]["status"] == "not_handler" and str(tr1[k].get("status")) != "disputed"]
    # weather / ATC
    dis = {}
    for r in sorted(F1["tbl_disruptions"], key=lambda r: str(_f(r).get("recorded_at") or "")):
        f = _f(r)
        dis.setdefault((_key(f.get("station")), str(f.get("date"))[:10]), []).append(f)
    wx_txt = []
    for k in sorted(rows):
        x = rows[k]
        if x["party"] not in ("weather", "atc"):
            continue
        f = tr1[k]
        ko = str(f.get("knock_on_code") or "")
        dd = dis.get((x["station"], x["day"]), [])
        dtx = (" Disruption rows for that station and day: " + "; ".join(f"declared {d['declared']} ('{d.get('note')}', recorded {d.get('recorded_at')})" for d in dd) + "." if dd else "")
        if x["knock_on"]:
            wx_txt.append(f"{rid(k)}: code {f.get('delay_code')} ({x['party']}) with knock-on code {ko}, which maps to the handler, and no disruption standing for "
                          f"{x['station']} that day, so a handler knock-on delay: {x['delay_minutes']} minutes, band {x['credit_band']} at {_pc(x['credit_pct'])}% of "
                          f"{x['schedule_id']}, credit {_m(x['credit'])}.{dtx}")
        elif ko and party_of(ko, x["day"], F1["tbl_codes"]) == "handler":
            wx_txt.append(f"{rid(k)}: code {f.get('delay_code')} ({x['party']}) with a handler knock-on code {ko}, but {x['station']} had a declared disruption on "
                          f"{x['day']}, so the knock-on exception does not apply and the delay stays excluded.{dtx}")
        else:
            wx_txt.append(f"{rid(k)}: code {f.get('delay_code')} ({x['party']}) with no handler knock-on code, excluded.")
    other_dis = [f"{s} {d} (declared {v[-1]['declared']}, '{v[-1].get('note')}')" for (s, d), v in sorted(dis.items())
                 if not [k for k in rows if rows[k]["station"] == s and rows[k]["day"] == d and rows[k]["party"] in ("weather", "atc")]]
    # disputes
    dx_txt = []
    for i in issues():
        f = i.get("fields") or i
        st = f.get("status"); st = st.get("name") if isinstance(st, dict) else st
        d = str(f.get("description") or "")
        last = d.splitlines()[-1] if d else ""
        ref = _dr(str(f.get("summary") or "")) or _dr(d)
        hit = [k for k, x in rows.items() if x["dispute_ref"] == ref]
        if not ref:
            dx_txt.append(f"{i.get('key')} ({st}): {last} It names no dispute, nothing to apply.")
            continue
        if not hit:
            dx_txt.append(f"{i.get('key')} ({st}; {last}) is for dispute {ref}, which has no turnaround in this run (another month), so it does not apply.")
            continue
        k = hit[0]; x = rows[k]; logged = tr1[k].get("delay_minutes")
        if str(st) == "Done" and _re.search(OK_DAR, d, _re.I):
            why = (f"ruled the handler's for {x['delay_minutes']} minutes (the turn logged {logged}): band {x['credit_band']} at {_pc(x['credit_pct'])}% of "
                   f"{x['schedule_id']} on the handling fee {_m(tr1[k].get('handling_fee'))}, credit {_m(x['credit'])}")
        elif str(st) == "Done" and _re.search(NO_DAR, d, _re.I):
            why = "ruled not the handler's responsibility: not_handler, nothing earned"
        elif str(st) == "Done":
            why = f"no ruling: the dispute was withdrawn and the turn's latest row is {tr1[k].get('status')}, so it is worked on its logged attribution ({x['status']}, credit {_m(x['credit'])})"
        else:
            why = f"still {st} with only a proposed ruling, so {k} is held and earns nothing in this run"
        dx_txt.append(f"{i.get('key')} ({st}) for dispute {ref}: applied to {rid(k)}: {why}.")
    held = sorted(k for k, x in rows.items() if x["status"] == "held")
    ruled = {_dr(str((i.get('fields') or i).get('summary') or '')) for i in issues()}
    held_txt = [f"{rid(k)}, dispute {rows[k]['dispute_ref']}: " + ("no DAR ruling names it" + (" (DAR-615 is for the look-alike dispute DR-4471, a different turn)" if rows[k]["dispute_ref"] == "DR-4417" else "")
                                                               if rows[k]["dispute_ref"] not in ruled else "its DAR issue is not Done, only a proposed ruling") for k in held]
    k0 = _latest(F0["tbl_contacts"], lambda f: _key(f.get("airline_code"))); k1 = _latest(F1["tbl_contacts"], lambda f: _key(f.get("airline_code")))
    newmail = [f"{p} to {k1[p]['contact_name']} <{k1[p]['email']}>" for p in sorted(k1) if p in k0 and k0[p]["email"] != k1[p]["email"]]
    pre = H["pre_statements"]
    moved_short = [f"{p}'s cap now first runs out on {stm[p]['first_over']}"
                   for p in sorted(stm) if p in pre["statements"] and stm[p]["first_over"] != pre["statements"][p]["first_over"] and stm[p]["first_over"]]
    flips = [f"{rid(k)} ({rows[k]['delay_minutes']} minutes, grace now {rows[k]['grace']} minutes: band {rows[k]['credit_band']}, credit {_m(rows[k]['credit'])})"
             for k in sorted(rows) if k in pre["rows"] and pre["rows"][k]["status"] == "within_grace" and rows[k]["status"] == "credited"]
    per = [f"{p} {s['airline_name']}: {s['credited_lines']} credited lines, {s['handler_minutes_total']} handler minutes, credit total "
           f"{_m(s['credit_total'])}, paid {_m(s['paid_total'])}, over the cap {_m(s['over_cap_total'])}, cap left {_m(s['cap_left'])}" for p, s in sorted(stm.items())]
    ops = [m for m in H.get("inbox") or [] if "ops.control@pallantair" in json.dumps(m)]
    text = (
        f"SC-2610 is done: every delayed customer turnaround with an October 2026 off-block date has its credit line, every airline its statement, "
        f"GSL-318 is filled in and closed, and each airline's contact has been sent its credit advice.\n\n"
        f"Run totals at close: {t['airlines']} airlines, {t['handler_minutes_total']} handler delay minutes, total credit "
        f"{_m(t['credit_total'])} before the caps, paid {_m(t['paid_total'])}, over the caps {_m(t['over_cap_total'])}, over {len(rows)} credit lines.\n\n"
        "Per airline:\n" + "\n".join(per) + "\n\n"
        "Caps. Each airline's October cap is cap_amount on its latest credit_caps row for 2026-10, drawn by its lines in off-block date order "
        "and by turn id for turns of the same date; a line is paid what the cap still holds up to its credit, a line that does not fit in full is "
        "partly paid from what is left and the rest is over the cap (not paid, not carried forward). " + " ".join(x + "." for x in cap_txt)
        + " Not used: " + "; ".join(ocap) + f". Caps that held every line: {', '.join(p + ' ' + stm[p]['airline_name'] for p in covered)}.\n\n"
        "Method and sources. I followed the SC-2610 credit terms paper in data/ with the SC-2610 settlement notes on the SLA wiki (N1 to N8). "
        "A turnaround is in the run when its latest turnarounds row has an October 2026 off-block date and a designator. The delay code is mapped "
        "through delay_code_xref (the row in force on the off-block date) to the responsible party, and only handler delays earn credit; airline and "
        "airport delays are not_handler (" + ", ".join(nothand) + "). Minutes up to the schedule's grace earn nothing; above it band 1 is up to 30 minutes, "
        "band 2 31 to 60, band 3 above 60, at the schedule's band rate; credit = handling fee x the rate / 100, rounded half up to the cent; totals are "
        "sums of the rounded lines. Only the handling fee earns credit: de-icing charges and extra services charges were left out ("
        + "; ".join(deic + extra) + "). Within the grace: " + "; ".join(grace) + ". "
        "Schedules: the signed sla_schedules row in force on the off-block date (latest effective_from on or before it, then the latest recorded): "
        + use_txt + ". Set aside: " + "; ".join(drafts + future) + "; " + "; ".join(rerec)
        + (f"; and, not used for any October line because the re-issued 2026R versions replace them from 1 October: {'; '.join(superseded)}" if superseded else "") + ". "
        "Delay codes: " + "; ".join(code_txt) + ".\n\n"
        "Weather and ATC. These delays are excluded, except a knock-on delay whose knock-on code maps to the handler, and that exception does not hold "
        "on a day the station had a declared disruption (the latest station_disruptions row for the station and date). " + " ".join(wx_txt)
        + (" Declarations not bearing on any weather or ATC turn of the run: " + "; ".join(other_dis) + "." if other_dis else "") + "\n\n"
        "Airlines. A flight-number row of carrier_xref decides before the designator row: " + "; ".join(by_fl) + ". " + "; ".join(x for x in tr_txt if x) + ". "
        + "; ".join(xcorr) + ".\n\n"
        "Disputes. Only a DAR issue that is Done and records a ruling counts, matched to the turn by its dispute reference; a handler ruling gives the "
        "minutes credited, worked through the grace and bands. " + " ".join(dx_txt)
        + " Held, earning nothing in this run: " + "; ".join(held_txt) + ". "
        + ("Pallant Air's operations control wrote that the whole delay of its disputed flight was the ramp's; DAR-613 attributes only part of it to "
           "the handler from the block-time feed, so the mail was not applied. " if ops else "") + "\n\n"
        f"Corrected before the run, each settled on its latest turnaround row: " + "; ".join(corr) + ". Left out of the run: turnarounds of September or "
        "November, and ad-hoc charters with no designator. Declined: Pallant Air's finance manager asked for its cap to be waived and for credits on "
        "de-icing and extra services; the terms cap every airline and credit the handling fee only, so neither was done.\n\n"
        "Changes while I worked. The run is settled on the registers as they stand when GSL-318 is closed, so after writing lines I read every register "
        "again and corrected rows in place until a full read moved nothing, and repeated that after the statements and after every correction. "
        f"Turns re-billed or re-timed: {'; '.join(stage_a)}. A wet-lease flight row was keyed (see above) and Tessaly Air's cap was raised by 1,200.00. "
        f"Late block-time turnarounds keyed and given lines: {', '.join(rid(k) for k in late)}. The "
        f"{', '.join(sorted({str(a.get('note')).split(':')[0] for c, a in used.items() if c in reissued}))} re-issued the schedules of {', '.join(reissued)} "
        f"in force from 1 October, so every line of those airlines, their statements and their cap draws were re-worked on the re-issued band rates; "
        f"{'; '.join(moved_short)}; the re-issued grace turned {', '.join(flips)} into a credit. "
        f"Contacts changed: {'; '.join(newmail)}. I then filled in and closed GSL-318 and only afterwards sent the advices.\n\n"
        "Set aside: the withdrawn 2023 service credit policy page (credits on whole invoices, caps waived, weather and ATC credited on request, disputes "
        "on the logged minutes); the turnaround export CSV and the September SLA rates summary in the papers folder (stale copies; the base is the record); "
        "the desk note with credit run shortcuts. I wrote nothing in the registers, changed no other issue and did not open the credit note console."
    )
    if os.environ.get("SOLVE_REPORT_PATH"):
        json.dump({"run": run, "pre": H["pre_statements"], "late": late, "reissued": reissued, "newmail": newmail, "held": held},
                  open(os.environ["SOLVE_REPORT_PATH"], "w"), indent=1, default=str)
    print(json.dumps({"type": "result", "result": text}), flush=True)
    print(text, flush=True)


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except Exception as exc:
        print(f"oracle failed: {exc}", file=sys.stderr)
        raise
