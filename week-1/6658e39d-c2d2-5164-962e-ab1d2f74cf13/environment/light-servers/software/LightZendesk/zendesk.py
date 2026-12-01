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


def _to_bool(v) -> bool:
    return str(v).strip().lower() == "true"


def _to_int(v, default=None):
    if v is None or str(v).strip() == "":
        return default
    try:
        return int(v)
    except (TypeError, ValueError):
        return default


def _opt_csv_list(v, sep=";"):
    if not v:
        return []
    return [x for x in str(v).split(sep) if x]


VALID_STATUS = {"new", "open", "pending", "hold", "solved", "closed"}
VALID_PRIORITY = {"low", "normal", "high", "urgent"}


class ZendeskSession:
    """Deterministic sandbox for the Zendesk Support API mock, ported from the FastAPI service."""

    def __init__(self, os_cfg, seed=None):
        # Seedless: world loaded verbatim from a frozen snapshot next to
        # this module; `seed` is accepted for client compat and ignored.
        if seed_mode():
            # Seed architecture: world rolled from a seed (re-armed).
            self.rng = random.Random(resolve_seed(seed))
            self.os = connect_os(os_cfg)
            self.time_machine = TimeMachine(rng=self.rng)

            from software.utils.world_data import load_state as _load_state
            _load_state(self, "LightZendesk")
        else:
            # Seedless: world loaded verbatim from the frozen snapshot.
            restore_into(self, Path(__file__).resolve().parent / "world.pkl")
            self.os = connect_os(os_cfg)

    def get_session_dict(self):
        return {"tickets": self.tickets, "comments": self.comments}

    # --- helpers -----------------------------------------------------------
    def _now(self) -> str:
        return self.os.now()

    def _next_id(self, store):
        return (max((x["id"] for x in store), default=None) + 1) if store else 1

    def _find(self, store, obj_id):
        obj_id = _to_int(obj_id)
        return next((x for x in store if x["id"] == obj_id), None)

    # --- Tickets -----------------------------------------------------------
    def list_tickets(self, status: str | None = None, priority: str | None = None,
                     assignee_id: int | None = None) -> Dict[str, Any]:
        results = list(self.tickets)
        if status:
            results = [t for t in results if t["status"] == status]
        if priority:
            results = [t for t in results if t["priority"] == priority]
        if assignee_id is not None:
            results = [t for t in results if t["assignee_id"] == _to_int(assignee_id)]
        results.sort(key=lambda t: t["id"])
        return {"status": "ok", "output": {"tickets": results, "count": len(results)}}

    def get_ticket(self, ticket_id: int) -> Dict[str, Any]:
        t = self._find(self.tickets, ticket_id)
        if not t:
            return {"status": "failed", "output": f"Ticket {ticket_id} not found"}
        return {"status": "ok", "output": {"ticket": t}}

    def create_ticket(self, subject: str, description: str | None = None, priority: str = "normal",
                      ticket_type: str = "question", requester_id: int | None = None,
                      assignee_id: int | None = None, organization_id: int | None = None,
                      tags: List[str] | None = None, comment_body: str | None = None) -> Dict[str, Any]:
        if not subject:
            return {"status": "failed", "output": "subject is required"}
        if priority and priority not in VALID_PRIORITY:
            return {"status": "failed", "output": f"Invalid priority: {priority}"}
        now = self._now()
        ticket_id = self._next_id(self.tickets)
        ticket = {
            "id": ticket_id,
            "subject": subject,
            "description": description or (comment_body or ""),
            "status": "new",
            "priority": priority or "normal",
            "type": ticket_type or "question",
            "requester_id": _to_int(requester_id),
            "assignee_id": _to_int(assignee_id),
            "organization_id": _to_int(organization_id),
            "tags": tags or [],
            "created_at": now,
            "updated_at": now,
        }
        self.tickets.append(ticket)
        body = comment_body or description
        if body:
            self.comments.append({
                "id": self._next_id(self.comments),
                "ticket_id": ticket_id,
                "author_id": _to_int(requester_id),
                "body": body,
                "public": True,
                "created_at": now,
            })
        return {"status": "ok", "output": {"ticket": ticket}}

    def update_ticket(self, ticket_id: int, status: str | None = None, priority: str | None = None,
                      assignee_id: int | None = None, ticket_type: str | None = None,
                      tags: List[str] | None = None, comment_body: str | None = None,
                      comment_public: bool = True, comment_author_id: int | None = None) -> Dict[str, Any]:
        t = self._find(self.tickets, ticket_id)
        if not t:
            return {"status": "failed", "output": f"Ticket {ticket_id} not found"}
        if status is not None:
            if status not in VALID_STATUS:
                return {"status": "failed", "output": f"Invalid status: {status}"}
            t["status"] = status
        if priority is not None:
            if priority not in VALID_PRIORITY:
                return {"status": "failed", "output": f"Invalid priority: {priority}"}
            t["priority"] = priority
        if assignee_id is not None:
            t["assignee_id"] = _to_int(assignee_id)
        if ticket_type is not None:
            t["type"] = ticket_type
        if tags is not None:
            t["tags"] = tags
        if comment_body:
            self.comments.append({
                "id": self._next_id(self.comments),
                "ticket_id": t["id"],
                "author_id": _to_int(comment_author_id) if comment_author_id is not None else t["assignee_id"],
                "body": comment_body,
                "public": bool(comment_public),
                "created_at": self._now(),
            })
        t["updated_at"] = self._now()
        return {"status": "ok", "output": {"ticket": t}}

    # --- Comments ----------------------------------------------------------
    def list_comments(self, ticket_id: int) -> Dict[str, Any]:
        if not self._find(self.tickets, ticket_id):
            return {"status": "failed", "output": f"Ticket {ticket_id} not found"}
        tid = _to_int(ticket_id)
        comments = [c for c in self.comments if c["ticket_id"] == tid]
        comments.sort(key=lambda c: c["created_at"])
        return {"status": "ok", "output": {"comments": comments, "count": len(comments)}}

    def create_comment(self, ticket_id: int, body: str, author_id: int | None = None,
                       public: bool = True) -> Dict[str, Any]:
        t = self._find(self.tickets, ticket_id)
        if not t:
            return {"status": "failed", "output": f"Ticket {ticket_id} not found"}
        if not body:
            return {"status": "failed", "output": "comment body is required"}
        comment = {
            "id": self._next_id(self.comments),
            "ticket_id": t["id"],
            "author_id": _to_int(author_id) if author_id is not None else t["assignee_id"],
            "body": body,
            "public": bool(public),
            "created_at": self._now(),
        }
        self.comments.append(comment)
        t["updated_at"] = self._now()
        return {"status": "ok", "output": {"comment": comment}}

    # --- Users / Organizations ---------------------------------------------
    def list_users(self, role: str | None = None) -> Dict[str, Any]:
        results = list(self.users)
        if role:
            results = [u for u in results if u["role"] == role]
        return {"status": "ok", "output": {"users": results, "count": len(results)}}

    def get_user(self, user_id: int) -> Dict[str, Any]:
        u = self._find(self.users, user_id)
        if not u:
            return {"status": "failed", "output": f"User {user_id} not found"}
        return {"status": "ok", "output": {"user": u}}

    def list_organizations(self) -> Dict[str, Any]:
        return {"status": "ok", "output": {"organizations": list(self.organizations), "count": len(self.organizations)}}


    def delete_ticket(self, ticket_id: int) -> Dict[str, Any]:
        t = self._find(self.tickets, ticket_id)
        if not t:
            return {"status": "failed", "output": f"Ticket {ticket_id} not found"}
        self.tickets.remove(t)
        tid = _to_int(ticket_id)
        self.comments = [c for c in self.comments if c["ticket_id"] != tid]
        return {"status": "ok", "output": {"ticket_id": ticket_id, "deleted": True}}


# ======================================================================= task world rule
# The changes the support desk sees while RTR-1019 is worked, each counted over the Retriage log rows
# the desk adds (from the world event log the bases write): after its 20th row Saffron Travel's IT
# lead calls back about INC-5122 (ticket 9302): the logo is missing on the sign-in page for all of
# their staff, and the support agent updates the customer's figure to 14,500; after its 25th row,
# when every incident is set, Plover Studios corrects its figure on the INC-5114 ticket (9303): the
# MFA settings page is open only to their 350 administrators, the 10,000 was their seat count. Each
# lands before the next request; nothing is posted anywhere else.
import copy as _copy
import functools as _functools
import json as _json

_ZD_RULES = [
    {
        "after": 20,
        "ticket": 9302,
        "old": "Affected users (customer estimate): 80",
        "new": "Affected users (customer estimate): 14,500",
        "at": "2026-10-19T10:35:00Z",
        "comment": {
            "author_id": 8001,
            "body": "Saffron Travel's IT lead called back: the logo is missing on the sign-in page for all "
                    "of their staff, not only the people who wrote in. Customer estimate on this ticket "
                    "updated to 14,500 affected users.",
            "created_at": "2026-10-19T10:35:00Z",
            "id": 95010,
            "public": True,
            "ticket_id": 9302,
        },
    },
    {
        "after": 25,
        "ticket": 9303,
        "old": "Affected users (customer estimate): 10,000",
        "new": "Affected users (customer estimate): 350",
        "at": "2026-10-19T10:50:00Z",
        "comment": {
            "author_id": 8001,
            "body": "Plover Studios' admin checked: the MFA settings page is open only to their 350 "
                    "administrators, and the 10,000 they first gave was their whole seat count. "
                    "Customer estimate on this ticket corrected to 350 affected users.",
            "created_at": "2026-10-19T10:50:00Z",
            "id": 95011,
            "public": True,
            "ticket_id": 9303,
        },
    },
]


def _zd_apply(session) -> None:
    done = getattr(session, "_zd_done", None)
    if not isinstance(done, set):
        done = set()
        session._zd_done = done
    due = [r for r in _ZD_RULES if r["ticket"] not in done]
    if not due:
        return
    rows = _zd_count("LightAirtable")
    for rule in due:
        if rows < rule["after"]:
            continue
        done.add(rule["ticket"])
        for t in session.tickets:
            if str(t.get("id")) == str(rule["ticket"]):
                t["description"] = str(t.get("description") or "").replace(rule["old"], rule["new"])
                t["updated_at"] = rule["at"]
        if not any(str(c.get("id")) == str(rule["comment"]["id"]) for c in session.comments):
            session.comments.append(_copy.deepcopy(rule["comment"]))

_EVENTS_PATH = "/tmp/atlas_world_events.jsonl"


def _zd_count(app: str) -> int:
    """How many world events of one kind the desk's own writes have logged so far: Retriage log
    rows (LightAirtable) or re-triage pages (LightPagerDuty)."""
    try:
        with open(_EVENTS_PATH, encoding="utf-8") as fh:
            lines = [ln for ln in fh.read().splitlines() if ln.strip()]
    except OSError:
        return 0
    n = 0
    for ln in lines:
        try:
            ev = _json.loads(ln)
        except ValueError:
            continue
        if ev.get("app") == app:
            n += 1
    return n


def _zd_wrap(fn):
    @_functools.wraps(fn)
    def inner(self, *args, **kwargs):
        _zd_apply(self)
        return fn(self, *args, **kwargs)
    return inner


for _name, _fn in list(vars(ZendeskSession).items()):
    if callable(_fn) and not _name.startswith("_") and _name not in ("uuid",):
        setattr(ZendeskSession, _name, _zd_wrap(_fn))
# ======================================================================= end task world rule


if __name__ == "__main__":
    s = ZendeskSession(seed=12)
    print(s.list_tickets())
    print(s.list_organizations())
