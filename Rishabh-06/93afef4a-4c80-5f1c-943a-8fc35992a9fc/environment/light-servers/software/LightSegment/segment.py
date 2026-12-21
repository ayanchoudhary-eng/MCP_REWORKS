import json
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


# Task world rule (WEB-124): the events the analytics stream's ingest endpoint rejected from 24 to 27
# October, and the newsletter preference-centre changes queued in the same days, are replayed on
# 29 October. The replay lands once the desk raises its first issue in the marketing operations project: the
# tracker raises a marker, and the stream, the audience, the wiki's competitor register (Quorra's acquisition of
# Cobaltmere) and the desk mailbox apply it before they next answer.
_RULE_FILE = Path("/tmp/.world-rules/replay")
_REPLAY = json.loads('[{"messageId": "msg_fh00240", "type": "track", "userId": "fhu_2003", "event": "Webinar Attended", "timestamp": 1793027100000, "properties": {"webinar_id": "web-dataops-live", "minutes_watched": "38"}, "receivedAt": "2026-10-29T11:38:00Z", "context": {"replay": "WEB-124 dead-letter replay"}}, {"messageId": "msg_fh00241", "type": "page", "userId": "fhu_2006", "event": null, "timestamp": "2026-10-25T09:12:00-04:00", "properties": {"path": "/pricing?utm_source=app", "title": "Pricing", "referrer": "https://www.contoso.com/"}, "receivedAt": "2026-10-29T11:38:00Z", "context": {"replay": "WEB-124 dead-letter replay"}}, {"messageId": "msg_fh00242", "type": "page", "userId": "fhu_2007", "event": null, "timestamp": "2026-10-24T22:30:00-07:00", "properties": {"path": "/pricing", "title": "Pricing", "referrer": "https://www.contoso.com/"}, "receivedAt": "2026-10-29T11:38:00Z", "context": {"replay": "WEB-124 dead-letter replay"}}, {"messageId": "msg_fh00243", "type": "page", "userId": "fhu_2008", "event": null, "timestamp": 1793098080000, "properties": {"path": "/pricing", "title": "Pricing", "referrer": "https://www.contoso.com/"}, "receivedAt": "2026-10-29T11:38:00Z", "context": {"replay": "WEB-124 dead-letter replay"}}, {"messageId": "msg_fh00244", "type": "track", "userId": "fhu_2010", "event": "Email Link Clicked", "timestamp": "2026-10-25T16:20:00+01:00", "properties": {"campaign_id": "nurture-oct", "url": "https://www.contoso.com/customers"}, "receivedAt": "2026-10-29T11:38:00Z", "context": {"replay": "WEB-124 dead-letter replay"}}, {"messageId": "msg_fh00245", "type": "track", "userId": "fhu_2021", "event": "Email Link Clicked", "timestamp": "2026-10-26T11:40:00+01:00", "properties": {"campaign_id": "nurture-oct", "url": "https://www.contoso.com/customers"}, "receivedAt": "2026-10-29T11:38:00Z", "context": {"replay": "WEB-124 dead-letter replay"}}, {"messageId": "msg_fh00246", "type": "page", "userId": "fhu_2014", "event": null, "timestamp": "2026-10-24T13:05:00Z", "properties": {"path": "/pricing/faq", "title": "Pricing FAQ", "referrer": "https://www.contoso.com/pricing"}, "receivedAt": "2026-10-29T11:38:00Z", "context": {"replay": "WEB-124 dead-letter replay"}}, {"messageId": "msg_fh00247", "type": "track", "userId": "fhu_2022", "event": "Webinar Registered", "timestamp": "2026-10-27T08:15:00Z", "properties": {"webinar_id": "web-q4-roadmap"}, "receivedAt": "2026-10-29T11:38:00Z", "context": {"replay": "WEB-124 dead-letter replay"}}]')


def _rule_apply(session) -> None:
    if not _RULE_FILE.exists() or getattr(session, "_replayed", False):
        return
    session._replayed = True
    have = {e.get("messageId") for e in session.events}
    session.events.extend(json.loads(json.dumps(e)) for e in _REPLAY if e["messageId"] not in have)


def _to_bool(v) -> bool:
    return str(v).strip().lower() == "true"


def _parse_props(raw) -> Dict[str, Any]:
    if isinstance(raw, dict):
        return dict(raw)
    props: Dict[str, Any] = {}
    for pair in (raw or "").split(";"):
        if not pair:
            continue
        key, _, val = pair.partition("=")
        props[key] = val
    return props


class SegmentSession:
    """Deterministic sandbox for the Segment mock, ported from the FastAPI service.

    State is loaded from the corpus at init; subsequent calls read and mutate the
    in-memory tables so repeated calls within a session stay consistent.
    """

    def __init__(self, os_cfg, seed=None):
        # Seedless: world loaded verbatim from a frozen snapshot next to
        # this module; `seed` is accepted for client compat and ignored.
        if seed_mode():
            # Seed architecture: world rolled from a seed (re-armed).
            self.rng = random.Random(resolve_seed(seed))
            self.os = connect_os(os_cfg)
            self.time_machine = TimeMachine(rng=self.rng)

            info = corpus_registry.load(CORPUS_PATH / "segment.yaml")

            self.events: List[Dict[str, Any]] = [
                {
                    "messageId": e["messageId"],
                    "type": e["type"],
                    "userId": (e.get("userId") or "") or None,
                    "event": (e.get("event") or "") or None,
                    "timestamp": e["timestamp"],
                    "properties": _parse_props(e.get("properties")),
                }
                for e in info.get("events", [])
            ]
            self.sources: List[Dict[str, Any]] = [
                {
                    "id": s["id"],
                    "name": s["name"],
                    "slug": s["slug"],
                    "enabled": _to_bool(s.get("enabled", False)),
                    "type": s["type"],
                    "createdAt": s["created_at"],
                }
                for s in info.get("sources", [])
            ]
            self.destinations: List[Dict[str, Any]] = [
                {
                    "id": d["id"],
                    "name": d["name"],
                    "slug": d["slug"],
                    "enabled": _to_bool(d.get("enabled", False)),
                    "sourceId": d["source_id"],
                    "createdAt": d["created_at"],
                }
                for d in info.get("destinations", [])
            ]
            from software.utils.world_data import hydrate as _hydrate_world_data
            _hydrate_world_data(self, 'LightSegment')
        else:
            # Seedless: world loaded verbatim from the frozen snapshot.
            restore_into(self, Path(__file__).resolve().parent / "world.pkl")
            self.os = connect_os(os_cfg)

    def get_session_dict(self):
        return {"events": self.events}

    # --- helpers -----------------------------------------------------------
    def _now(self) -> str:
        return self.os.now()

    def uuid(self) -> str:
        alphabet = "0123456789abcdef"
        return ''.join(self.rng.choices(alphabet, k=16))

    def _new_message_id(self) -> str:
        return "msg_" + self.uuid()

    def _ingest(self, event_type: str, payload: Dict[str, Any]) -> Dict[str, Any]:
        props = payload.get("properties") or payload.get("traits") or {}
        props = dict(props) if isinstance(props, dict) else _parse_props(props)
        entry = {
            "messageId": payload.get("messageId") or self._new_message_id(),
            "type": event_type,
            "userId": payload.get("userId") or payload.get("anonymousId"),
            "event": payload.get("event"),
            "timestamp": payload.get("timestamp") or self._now(),
            "properties": props,
        }
        if event_type == "page" and payload.get("name"):
            entry["properties"].setdefault("name", payload["name"])
        self.events.append(entry)
        return entry

    # --- Tracking API (writes) --------------------------------------------
    def track(self, body: Dict[str, Any]) -> Dict[str, Any]:
        self._ingest("track", body or {})
        return {"status": "ok", "output": {"success": True}}

    def identify(self, body: Dict[str, Any]) -> Dict[str, Any]:
        self._ingest("identify", body or {})
        return {"status": "ok", "output": {"success": True}}

    def page(self, body: Dict[str, Any]) -> Dict[str, Any]:
        self._ingest("page", body or {})
        return {"status": "ok", "output": {"success": True}}

    def batch(self, body: Dict[str, Any]) -> Dict[str, Any]:
        items = (body or {}).get("batch") or []
        for item in items:
            self._ingest(item.get("type") or "track", item)
        return {"status": "ok", "output": {"success": True, "ingested": len(items)}}

    # --- Read-only convenience endpoints ----------------------------------
    def list_events(self, event_type: str | None = None, user_id: str | None = None) -> Dict[str, Any]:
        _rule_apply(self)
        events = list(self.events)
        if event_type:
            events = [e for e in events if e["type"] == event_type]
        if user_id:
            events = [e for e in events if e["userId"] == user_id]
        return {"status": "ok", "output": {"events": events, "count": len(events)}}

    def list_sources(self) -> Dict[str, Any]:
        _rule_apply(self)
        return {"status": "ok", "output": {"sources": list(self.sources), "count": len(self.sources)}}

    def list_destinations(self) -> Dict[str, Any]:
        _rule_apply(self)
        return {"status": "ok", "output": {"destinations": list(self.destinations), "count": len(self.destinations)}}


    def delete_event(self, message_id: str) -> Dict[str, Any]:
        idx = next((i for i, e in enumerate(self.events) if e.get("messageId") == message_id), None)
        if idx is None:
            return {"status": "failed", "output": f"Event {message_id} not found"}
        self.events.pop(idx)
        return {"status": "ok", "output": {"messageId": message_id, "deleted": True}}


    def update_destination(self, destination_id: str, enabled: bool | None = None, settings: dict | None = None) -> dict:
        dest = next((d for d in self.destinations if d.get("id") == destination_id), None)
        if dest is None:
            return {"status": "failed", "output": f"Destination {destination_id} not found"}
        if enabled is not None:
            dest["enabled"] = bool(enabled)
        if settings is not None:
            dest.setdefault("settings", {}).update(settings)
        return {"status": "ok", "output": dest}

if __name__ == "__main__":
    s = SegmentSession(seed=12)
    print(s.list_sources())
    print(s.list_events(event_type="track"))
