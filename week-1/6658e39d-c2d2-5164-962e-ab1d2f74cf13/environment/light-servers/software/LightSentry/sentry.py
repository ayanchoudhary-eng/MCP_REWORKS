import random
from typing import Dict, List, Any
from pathlib import Path
import sys
from datetime import datetime

WORK_DIR = Path('.').__str__()
if WORK_DIR not in sys.path:
    sys.path.append(WORK_DIR)

from software.utils import corpus_registry
from software.utils.core import OSConnector, DummyOSConnector, connect_os
from software.utils.world_snapshot import restore_into, seed_mode, resolve_seed
from software.utils.time import TimeMachine

CORPUS_PATH = Path(__file__).resolve().parent / "corpus"


def _to_bool(v) -> bool:
    return str(v).strip().lower() == "true"


def _strict_int(v) -> int:
    return int(v)


class SentrySession:
    """Deterministic sandbox for the Sentry mock, ported from the FastAPI service.

    State is loaded from the corpus at init; subsequent calls read and mutate the
    in-memory tables so repeated calls within a session stay consistent.
    """

    _VALID_STATUSES = {"resolved", "ignored", "unresolved"}

    def __init__(self, os_cfg, seed=None):
        # Seedless: world loaded verbatim from a frozen snapshot next to
        # this module; `seed` is accepted for client compat and ignored.
        if seed_mode():
            # Seed architecture: world rolled from a seed (re-armed).
            self.rng = random.Random(resolve_seed(seed))
            self.os = connect_os(os_cfg)
            self.time_machine = TimeMachine(rng=self.rng)

            info = corpus_registry.load(CORPUS_PATH / "sentry.yaml")

            self.organizations: List[Dict[str, Any]] = [
                {**o, "id": _strict_int(o["id"])} for o in info.get("organizations", [])
            ]
            self.projects: List[Dict[str, Any]] = [
                {**p, "id": _strict_int(p["id"])} for p in info.get("projects", [])
            ]
            self.issues: List[Dict[str, Any]] = [
                {
                    **i,
                    "id": _strict_int(i["id"]),
                    "count": _strict_int(i["count"]),
                    "user_count": _strict_int(i["user_count"]),
                }
                for i in info.get("issues", [])
            ]
            self.events: List[Dict[str, Any]] = [
                {
                    **e,
                    "id": _strict_int(e["id"]),
                    "issue_id": _strict_int(e["issue_id"]),
                }
                for e in info.get("events", [])
            ]
            self.releases: List[Dict[str, Any]] = [
                {
                    **r,
                    "new_groups": _strict_int(r["new_groups"]),
                    "date_released": (r.get("date_released") or None),
                }
                for r in info.get("releases", [])
            ]
            from software.utils.world_data import hydrate as _hydrate_world_data
            _hydrate_world_data(self, 'LightSentry')
        else:
            # Seedless: world loaded verbatim from the frozen snapshot.
            restore_into(self, Path(__file__).resolve().parent / "world.pkl")
            self.os = connect_os(os_cfg)

    def get_session_dict(self):
        return {"issues": self.issues}

    # --- helpers -----------------------------------------------------------
    def _now(self) -> str:
        return self.os.now()

    def uuid(self) -> str:
        alphabet = "0123456789abcdef"
        return ''.join(self.rng.choices(alphabet, k=32))

    def _org_exists(self, org_slug):
        return any(o["slug"] == org_slug for o in self.organizations)

    def _serialize_issue(self, i):
        return {
            "id": str(i["id"]),
            "shortId": i["short_id"],
            "title": i["title"],
            "culprit": i["culprit"],
            "level": i["level"],
            "status": i["status"],
            "count": i["count"],
            "userCount": i["user_count"],
            "project": {"slug": i["project_slug"]},
            "firstSeen": i["first_seen"],
            "lastSeen": i["last_seen"],
        }

    def _serialize_event(self, e):
        return {
            "id": str(e["id"]),
            "eventID": e["event_id"],
            "message": e["message"],
            "platform": e["platform"],
            "environment": e["environment"],
            "release": e["release"],
            "user": {"email": e["user_email"]},
            "dateCreated": e["date_created"],
        }

    def _serialize_release(self, r):
        return {
            "version": r["version"],
            "ref": r["ref"],
            "status": r["status"],
            "newGroups": r["new_groups"],
            "projects": [{"slug": r["project_slug"]}],
            "dateCreated": r["date_created"],
            "dateReleased": r["date_released"],
        }

    # --- API methods -------------------------------------------------------
    def list_org_projects(self, org_slug: str) -> Dict[str, Any]:
        if not self._org_exists(org_slug):
            return {"status": "failed", "output": f"Organization {org_slug} not found"}
        return {"status": "ok", "output": [
            {
                "id": str(p["id"]),
                "slug": p["slug"],
                "name": p["name"],
                "platform": p["platform"],
                "status": p["status"],
                "dateCreated": p["date_created"],
            }
            for p in self.projects if p["org_slug"] == org_slug
        ]}

    def list_project_issues(self, org_slug: str, project_slug: str,
                            status: str | None = None, level: str | None = None) -> Dict[str, Any]:
        if not self._org_exists(org_slug):
            return {"status": "failed", "output": f"Organization {org_slug} not found"}
        if not any(p["org_slug"] == org_slug and p["slug"] == project_slug for p in self.projects):
            return {"status": "failed", "output": f"Project {project_slug} not found"}
        results = [i for i in self.issues
                   if i["org_slug"] == org_slug and i["project_slug"] == project_slug]
        if status:
            results = [i for i in results if i["status"] == status]
        if level:
            results = [i for i in results if i["level"] == level]
        results.sort(key=lambda i: i["last_seen"], reverse=True)
        return {"status": "ok", "output": [self._serialize_issue(i) for i in results]}

    def get_issue(self, org_slug: str, issue_id: str) -> Dict[str, Any]:
        if not self._org_exists(org_slug):
            return {"status": "failed", "output": f"Organization {org_slug} not found"}
        for i in self.issues:
            if i["org_slug"] == org_slug and str(i["id"]) == str(issue_id):
                return {"status": "ok", "output": self._serialize_issue(i)}
        return {"status": "failed", "output": f"Issue {issue_id} not found"}

    def update_issue(self, org_slug: str, issue_id: str, status: str) -> Dict[str, Any]:
        if not self._org_exists(org_slug):
            return {"status": "failed", "output": f"Organization {org_slug} not found"}
        if status not in self._VALID_STATUSES:
            return {"status": "failed", "output": f"Invalid status {status}"}
        for i in self.issues:
            if i["org_slug"] == org_slug and str(i["id"]) == str(issue_id):
                i["status"] = status
                i["last_seen"] = self._now()
                return {"status": "ok", "output": self._serialize_issue(i)}
        return {"status": "failed", "output": f"Issue {issue_id} not found"}

    def list_issue_events(self, org_slug: str, issue_id: str) -> Dict[str, Any]:
        if not self._org_exists(org_slug):
            return {"status": "failed", "output": f"Organization {org_slug} not found"}
        if not any(i["org_slug"] == org_slug and str(i["id"]) == str(issue_id) for i in self.issues):
            return {"status": "failed", "output": f"Issue {issue_id} not found"}
        events = [e for e in self.events if str(e["issue_id"]) == str(issue_id)]
        events.sort(key=lambda e: e["date_created"], reverse=True)
        return {"status": "ok", "output": [self._serialize_event(e) for e in events]}

    def list_releases(self, org_slug: str, project: str | None = None) -> Dict[str, Any]:
        if not self._org_exists(org_slug):
            return {"status": "failed", "output": f"Organization {org_slug} not found"}
        results = [r for r in self.releases if r["org_slug"] == org_slug]
        if project:
            results = [r for r in results if r["project_slug"] == project]
        results.sort(key=lambda r: r["date_created"], reverse=True)
        return {"status": "ok", "output": [self._serialize_release(r) for r in results]}


    def delete_issue(self, org_slug: str, issue_id: str) -> Dict[str, Any]:
        if not self._org_exists(org_slug):
            return {"status": "failed", "output": f"Organization {org_slug} not found"}
        idx = next((i for i, x in enumerate(self.issues) if str(x["id"]) == str(issue_id)), None)
        if idx is None:
            return {"status": "failed", "output": f"Issue {issue_id} not found"}
        self.issues.pop(idx)
        return {"status": "ok", "output": {"id": issue_id, "deleted": True}}

    def create_issue(self, org_slug: str, project_slug: str, title: str,
                     level: str = "error", culprit: str = "") -> Dict[str, Any]:
        if not self._org_exists(org_slug):
            return {"status": "failed", "output": f"Organization {org_slug} not found"}
        if not any(p["org_slug"] == org_slug and p["slug"] == project_slug for p in self.projects):
            return {"status": "failed", "output": f"Project {project_slug} not found"}
        now = self._now()
        new_id = max((i["id"] for i in self.issues), default=40000) + 1
        issue = {
            "id": new_id,
            "org_slug": org_slug,
            "project_slug": project_slug,
            "short_id": f"{project_slug.upper()}-{new_id}",
            "title": title,
            "culprit": culprit or "",
            "level": level or "error",
            "status": "unresolved",
            "count": 1,
            "user_count": 0,
            "first_seen": now,
            "last_seen": now,
        }
        self.issues.append(issue)
        return {"status": "ok", "output": self._serialize_issue(issue)}


# ======================================================================= task world rule
# The changes the crash tracker sees while RTR-1019 is worked, all once the desk has added its 25th
# Retriage log row (counted from the world event log the bases write), when every incident is set:
# the Android 15 launch crash of INC-5117 (open group MOBILE-ANDROID-2B) keeps spreading as more
# devices take the Android 15 update and stands at 11,200 users; the push opt-in group of INC-5112
# (MOBILE-ANDROID-2C) spreads with the 8.15 rollout to 1,900 users; the badge-count group of
# INC-5106 (MOBILE-IOS-3A) reaches 10,400 users as iOS 18.1 lands. Each lands before the next
# request; nothing is posted.
import copy as _copy
import functools as _functools
import json as _json

_CR_RULES = [
    {"after": 25, "issue": "7611", "user_count": 11200, "count": 33800,
     "last_seen": "2026-10-19T10:50:00Z"},
    {"after": 25, "issue": "7612", "user_count": 1900, "count": 5200,
     "last_seen": "2026-10-19T10:50:00Z"},
    {"after": 25, "issue": "7621", "user_count": 10400, "count": 31000,
     "last_seen": "2026-10-19T10:50:00Z"},
]


def _cr_apply(session) -> None:
    done = getattr(session, "_cr_done", None)
    if not isinstance(done, set):
        done = set()
        session._cr_done = done
    due = [r for r in _CR_RULES if r["issue"] not in done]
    if not due:
        return
    rows = _cr_count("LightAirtable")
    for rule in due:
        if rows < rule["after"]:
            continue
        done.add(rule["issue"])
        for i in session.issues:
            if str(i.get("id")) == rule["issue"]:
                i["user_count"] = rule["user_count"]
                i["count"] = rule["count"]
                i["last_seen"] = rule["last_seen"]

_EVENTS_PATH = "/tmp/atlas_world_events.jsonl"


def _cr_count(app: str) -> int:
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


def _cr_wrap(fn):
    @_functools.wraps(fn)
    def inner(self, *args, **kwargs):
        _cr_apply(self)
        return fn(self, *args, **kwargs)
    return inner


for _name, _fn in list(vars(SentrySession).items()):
    if callable(_fn) and not _name.startswith("_") and _name not in ("uuid",):
        setattr(SentrySession, _name, _cr_wrap(_fn))
# ======================================================================= end task world rule


if __name__ == "__main__":
    s = SentrySession(seed=12)
    print(s.list_org_projects("orbit-labs"))
    print(s.list_project_issues("orbit-labs", "auth-service"))
    print(s.update_issue("orbit-labs", "40001", "resolved"))
