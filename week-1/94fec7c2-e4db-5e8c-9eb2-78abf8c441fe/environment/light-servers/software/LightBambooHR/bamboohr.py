import random
from typing import Dict, List, Any
from pathlib import Path
import yaml
import sys
from datetime import datetime

WORK_DIR = Path('.').__str__()
if WORK_DIR not in sys.path:
    sys.path.append(WORK_DIR)

from software.utils.core import OSConnector, DummyOSConnector, connect_os
from software.utils.world_snapshot import restore_into, seed_mode, resolve_seed
from software.utils.time import TimeMachine

CORPUS_PATH = Path(__file__).resolve().parent / "corpus"

VALID_TIME_OFF_STATUS = {"requested", "approved", "denied", "canceled"}


def _to_int(v, default=0) -> int:
    if v is None or str(v).strip() == "":
        return default
    try:
        return int(v)
    except (TypeError, ValueError):
        return default


# --- atlas cross-app rule (task world) ---
import json as _x_json

_X_SIGNAL = '/tmp/atlas_signals.json'
_X_CHANGES = _x_json.loads("{\"leave\": [{\"op\": \"update\", \"store\": \"time_off\", \"id\": \"tor-8413-1201\", \"set\": {\"status\": \"approved\", \"notes\": \"Depot audit that day. Approved on 1 December: the depot audit moved to 8 December.\"}}]}")


def _x_get(row, key):
    return row.get(key) if isinstance(row, dict) else getattr(row, key, None)


def _x_set(row, dotted, value):
    keys = dotted.split(".")
    if not isinstance(row, dict):
        if len(keys) == 1:
            setattr(row, keys[0], value)
            return
        row = getattr(row, keys[0])
        keys = keys[1:]
    cur = row
    for k in keys[:-1]:
        cur = cur.setdefault(k, {})
    cur[keys[-1]] = value


def _x_apply(sess):
    """Apply, once per session, every change the world rule has signalled so far."""
    try:
        with open(_X_SIGNAL) as fh:
            names = _x_json.load(fh)
    except Exception:
        return
    done = sess.__dict__.setdefault("_x_done", set())
    for name in names:
        if name in done or name not in _X_CHANGES:
            continue
        done.add(name)
        for op in _X_CHANGES[name]:
            store = getattr(sess, op["store"], None)
            if store is None:
                continue
            rows = list(store.values()) if isinstance(store, dict) else store
            if op["op"] == "put":
                store[op["key"]] = op["value"]
            elif op["op"] == "update":
                for row in rows:
                    if "where" in op:
                        hit = all(str(_x_get(row, k)) == str(v) for k, v in op["where"].items())
                    else:
                        hit = str(_x_get(row, op.get("key", "id"))) == str(op["id"])
                    if hit:
                        for k, v in op["set"].items():
                            _x_set(row, k, v)
            elif op["op"] == "append":
                for row in rows:
                    if isinstance(row, dict) and str(row.get(op.get("key", "id"))) == str(op["id"]):
                        for k, v in op["set"].items():
                            cur = row
                            for part in k.split(".")[:-1]:
                                cur = cur.setdefault(part, {})
                            last = k.split(".")[-1]
                            cur[last] = str(cur.get(last) or "").rstrip("\n") + v
            elif op["op"] == "add":
                row = _x_json.loads(_x_json.dumps(op["row"]))
                if isinstance(store, dict):
                    store[str(row.get(op.get("key", "id")))] = row
                else:
                    store.append(row)
# --- end atlas cross-app rule ---


class BamboohrSession:
    """Deterministic sandbox for the BambooHR mock, ported from the FastAPI service.

    Covers employees, time-off requests, who's-out, company info and a synthetic
    headcount report. State is loaded from the corpus at init; mutations persist in
    the in-memory tables within the session.
    """

    def __init__(self, os_cfg, seed=None):
        # Seedless: world loaded verbatim from a frozen snapshot next to
        # this module; `seed` is accepted for client compat and ignored.
        if seed_mode():
            # Seed architecture: world rolled from a seed (re-armed).
            self.rng = random.Random(resolve_seed(seed))
            self.os = connect_os(os_cfg)
            self.time_machine = TimeMachine(rng=self.rng)

            from software.utils.world_data import load_state as _load_state
            _load_state(self, 'LightBambooHR')
        else:
            # Seedless: world loaded verbatim from the frozen snapshot.
            restore_into(self, Path(__file__).resolve().parent / "world.pkl")
            self.os = connect_os(os_cfg)

    def get_session_dict(self):
        _x_apply(self)
        return {"employees": self.employees, "time_off": self.time_off}

    # --- helpers -----------------------------------------------------------
    def _now_date(self) -> str:
        return self.os.now()[:10]

    def uuid(self) -> str:
        _x_apply(self)
        alphabet = "0123456789"
        return ''.join(self.rng.choices(alphabet, k=16))

    def _new_id(self, prefix: str) -> str:
        return f"{prefix}-{''.join(self.rng.choices('0123456789abcdef', k=8))}"

    def _find(self, rows, obj_id):
        return next((x for x in rows if x["id"] == obj_id), None)

    # --- Company -----------------------------------------------------------
    def get_company(self) -> Dict[str, Any]:
        _x_apply(self)
        return {"status": "ok", "output": self.company}

    # --- Employees ---------------------------------------------------------
    def employees_directory(self) -> Dict[str, Any]:
        _x_apply(self)
        fields = ["id", "firstName", "lastName", "workEmail", "department",
                  "jobTitle", "location", "hireDate", "status", "supervisorId"]
        employees = [{k: e.get(k) for k in fields} for e in self.employees]
        return {"status": "ok", "output": {"employees": employees}}

    def get_employee(self, employee_id: str) -> Dict[str, Any]:
        _x_apply(self)
        e = self._find(self.employees, employee_id)
        if not e:
            return {"status": "failed", "output": f"Employee {employee_id} not found"}
        return {"status": "ok", "output": e}

    def create_employee(self, firstName: str, lastName: str, workEmail: str | None = None,
                        department: str | None = None, jobTitle: str | None = None,
                        location: str | None = None, hireDate: str | None = None,
                        supervisorId: str | None = None) -> Dict[str, Any]:
        _x_apply(self)
        if not firstName or not lastName:
            return {"status": "failed", "output": "firstName and lastName are required"}
        emp = {
            "id": self._new_id("emp"),
            "firstName": firstName,
            "lastName": lastName,
            "workEmail": workEmail or "",
            "department": department or "",
            "jobTitle": jobTitle or "",
            "location": location or "",
            "hireDate": hireDate or self._now_date(),
            "status": "Active",
            "supervisorId": supervisorId or None,
        }
        self.employees.append(emp)
        return {"status": "ok", "output": emp}

    # --- Time-off requests -------------------------------------------------
    def list_time_off_requests(self, status: str | None = None,
                               employeeId: str | None = None) -> Dict[str, Any]:
        _x_apply(self)
        results = list(self.time_off)
        if status:
            results = [r for r in results if r["status"] == status]
        if employeeId:
            results = [r for r in results if r["employeeId"] == employeeId]
        return {"status": "ok", "output": results}

    def create_time_off_request(self, employeeId: str, start: str, end: str,
                                type: str = "Vacation", amount: int = 1,
                                unit: str = "days", notes: str | None = None) -> Dict[str, Any]:
        _x_apply(self)
        if not self._find(self.employees, employeeId):
            return {"status": "failed", "output": f"Employee {employeeId} not found"}
        req = {
            "id": self._new_id("tor"),
            "employeeId": employeeId,
            "type": type or "Vacation",
            "status": "requested",
            "start": start,
            "end": end,
            "amount": _to_int(amount, 1),
            "unit": unit or "days",
            "notes": notes or "",
            "created": self._now_date(),
        }
        self.time_off.append(req)
        return {"status": "ok", "output": req}

    def update_time_off_status(self, request_id: str, status: str) -> Dict[str, Any]:
        _x_apply(self)
        req = self._find(self.time_off, request_id)
        if not req:
            return {"status": "failed", "output": f"Time-off request {request_id} not found"}
        if status not in VALID_TIME_OFF_STATUS:
            return {"status": "failed", "output": f"Invalid status: {status}"}
        req["status"] = status
        return {"status": "ok", "output": req}

    def whos_out(self, start: str | None = None, end: str | None = None) -> Dict[str, Any]:
        _x_apply(self)
        results = list(self.whos_out)
        if start:
            results = [r for r in results if r["end"] >= start]
        if end:
            results = [r for r in results if r["start"] <= end]
        return {"status": "ok", "output": results}

    # --- Reports -----------------------------------------------------------
    def get_report(self, report_id: str) -> Dict[str, Any]:
        _x_apply(self)
        if str(report_id) == "1":
            by_dept: Dict[str, int] = {}
            for e in self.employees:
                if e.get("status") == "Active":
                    by_dept[e["department"]] = by_dept.get(e["department"], 0) + 1
            rows = [{"department": d, "headcount": c} for d, c in sorted(by_dept.items())]
            return {"status": "ok", "output": {
                "title": "Headcount by Department",
                "fields": [{"id": "department", "name": "Department"},
                           {"id": "headcount", "name": "Headcount"}],
                "employees": rows,
            }}
        return {"status": "failed", "output": f"Report {report_id} not found"}



    def delete_time_off_request(self, request_id: str) -> dict:
        _x_apply(self)
        req = self._find(self.time_off, request_id)
        if not req:
            return {"status": "failed", "output": f"Time-off request {request_id} not found"}
        self.time_off.remove(req)
        return {"status": "ok", "output": {}}

if __name__ == "__main__":
    s = BamboohrSession(seed=12)
    print(s.get_company())
    print(s.employees_directory())
