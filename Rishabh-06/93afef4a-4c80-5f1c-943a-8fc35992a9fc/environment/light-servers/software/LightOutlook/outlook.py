import json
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

_ME_NAME = "Alex Carter"
_ME_ADDRESS = "alex.carter@contoso.com"


def _to_bool(v) -> bool:
    return str(v).strip().lower() == "true"


# Task world rule (WEB-124): the events the analytics stream's ingest endpoint rejected from 24 to 27
# October, and the newsletter preference-centre changes queued in the same days, are replayed on
# 29 October. The replay lands once the desk raises its first issue in the marketing operations project: the
# tracker raises a marker, and the stream, the audience, the wiki's competitor register (Quorra's acquisition of
# Cobaltmere) and the desk mailbox apply it before they next answer.
_RULE_FILE = Path("/tmp/.world-rules/replay")
_RULE_MESSAGES = json.loads('[{"id": "AAMkAGfh0000006", "from_address": "data.platform@contoso.com", "from_name": "Data platform", "to_address": "alex.carter@contoso.com", "to_name": "Alex Carter", "subject": "WEB-124 replay done: ingest dead-letter queue, 24-27 October", "bodyPreview": "Hi Alex, the WEB-124 replay is in as of 11:38 UTC today. The 8 events the analytics stream\'s ingest endpoint rejected between 24 and 27 October are now in the stream (messageIds msg_fh00240 to msg_fh00247), each with its original timestamp as the SDK sent it, so web events keep their local offsets and mobile events are epoch milliseconds. The newsletter preference-centre changes queued in the same days have been applied to the audience (2 members). These are ordinary activity and ordinary preference changes; nothing else in the stream or the audience was touched. Anything read from the stream or the audience before 11:38 UTC today does not include them. Data platform", "contentType": "text", "isRead": false, "importance": "normal", "receivedDateTime": "2026-10-29T11:39:00Z"}, {"id": "AAMkAGfh0000007", "from_address": "market.intel@contoso.com", "from_name": "Market intelligence", "to_address": "alex.carter@contoso.com", "to_name": "Alex Carter", "subject": "Competitor register: cobaltmere.example added", "bodyPreview": "Quorra Analytics completed its acquisition of Cobaltmere on 27 October, so Cobaltmere is now part of a competitor. cobaltmere.example has been added to the competitor domain register on the wiki today (cobaltmere-mining.example redirects to it). Every other entry is unchanged. Market intelligence", "contentType": "text", "isRead": false, "importance": "normal", "receivedDateTime": "2026-10-29T11:44:00Z"}]')


def _rule_apply(session) -> None:
    if not _RULE_FILE.exists():
        return
    have = {m.get("id") for m in session.messages}
    session.messages.extend(dict(m) for m in _RULE_MESSAGES if m["id"] not in have)


# Task layer: the corpus rows of this server do not carry every field its serializers read, so a
# listing tool raised. They are completed here; the world_data overlay cannot repair a corpus row.
def _complete_rows(session) -> None:
    for c in session.contacts:
        name = c.get("displayName", "")
        addresses = c.get("emailAddresses") or [{}]
        c.setdefault("givenName", name.split(" ")[0])
        c.setdefault("surname", name.split(" ")[-1])
        c.setdefault("email", addresses[0].get("address", ""))
        c.setdefault("jobTitle", "")
        c.setdefault("companyName", "")
        c.setdefault("mobilePhone", "")
    for e in session.events:
        for side in ("start", "end"):
            if isinstance(e.get(side), dict):
                e[side] = e[side].get("dateTime", "")
        e.setdefault("isOnlineMeeting", False)
        e.setdefault("location", "")
        e.setdefault("organizer_name", "")
        e.setdefault("organizer_address", "")
        e.setdefault("attendees", [])


class OutlookSession:
    """Deterministic sandbox for the Outlook (Microsoft Graph) mock, ported from the FastAPI service."""

    def __init__(self, os_cfg, seed=None):
        # Seedless: world loaded verbatim from a frozen snapshot next to
        # this module; `seed` is accepted for client compat and ignored.
        if seed_mode():
            # Seed architecture: world rolled from a seed (re-armed).
            self.rng = random.Random(resolve_seed(seed))
            self.os = connect_os(os_cfg)
            self.time_machine = TimeMachine(rng=self.rng)

            # World data loaded verbatim from corpus/state.json (no cooking).
            from software.utils.world_data import load_state as _load_state
            _load_state(self, 'LightOutlook')
            _complete_rows(self)
        else:
            # Seedless: world loaded verbatim from the frozen snapshot.
            restore_into(self, Path(__file__).resolve().parent / "world.pkl")
            self.os = connect_os(os_cfg)

    def get_session_dict(self):
        return {"messages": self.messages}

    # --- helpers -----------------------------------------------------------
    def _now(self) -> str:
        return self.os.now()

    def uuid(self) -> str:
        alphabet = "0123456789abcdef"
        return ''.join(self.rng.choices(alphabet, k=12))

    def _serialize_message(self, m):
        return {
            "id": m["id"],
            "subject": m["subject"],
            "bodyPreview": m["bodyPreview"],
            "importance": m["importance"],
            "isRead": m["isRead"],
            "receivedDateTime": m["receivedDateTime"],
            "from": {"emailAddress": {"name": m["from_name"], "address": m["from_address"]}},
            "toRecipients": [{"emailAddress": {"name": m["to_name"], "address": m["to_address"]}}],
            "body": {"contentType": m["contentType"], "content": m["bodyPreview"]},
        }

    def _serialize_event(self, e):
        return {
            "id": e["id"],
            "subject": e["subject"],
            "isAllDay": e["isAllDay"],
            "isOnlineMeeting": e["isOnlineMeeting"],
            "start": {"dateTime": e["start"], "timeZone": "UTC"},
            "end": {"dateTime": e["end"], "timeZone": "UTC"},
            "location": {"displayName": e["location"]},
            "organizer": {"emailAddress": {"name": e["organizer_name"], "address": e["organizer_address"]}},
            "attendees": [
                {"emailAddress": {"address": a}, "type": "required"} for a in e["attendees"]
            ],
        }

    def _serialize_contact(self, c):
        return {
            "id": c["id"],
            "displayName": c["displayName"],
            "givenName": c["givenName"],
            "surname": c["surname"],
            "emailAddresses": [{"address": c["email"], "name": c["displayName"]}],
            "jobTitle": c["jobTitle"],
            "companyName": c["companyName"],
            "mobilePhone": c["mobilePhone"],
        }

    # --- Messages ----------------------------------------------------------
    def list_messages(self, is_read: bool | None = None) -> Dict[str, Any]:
        _rule_apply(self)
        msgs = list(self.messages)
        if is_read is not None:
            msgs = [m for m in msgs if m["isRead"] == is_read]
        msgs = sorted(msgs, key=lambda m: m["receivedDateTime"], reverse=True)
        return {"status": "ok", "output": {"value": [self._serialize_message(m) for m in msgs]}}

    def get_message(self, message_id: str) -> Dict[str, Any]:
        _rule_apply(self)
        for m in self.messages:
            if m["id"] == message_id:
                return {"status": "ok", "output": self._serialize_message(m)}
        return {"status": "failed", "output": f"Message {message_id} not found"}

    def send_mail(self, subject: str | None, content: str | None, to_recipients: List[str],
                  content_type: str = "HTML") -> Dict[str, Any]:
        _rule_apply(self)
        if not to_recipients:
            return {"status": "failed", "output": "message.toRecipients is required"}
        to_address = to_recipients[0]
        msg = {
            "id": "AAMkAGsent" + self.uuid(),
            "subject": subject or "(no subject)",
            "from_name": _ME_NAME,
            "from_address": _ME_ADDRESS,
            "to_name": to_address,
            "to_address": to_address,
            "bodyPreview": (content or "")[:255],
            "contentType": (content_type or "HTML").lower(),
            "isRead": True,
            "importance": "normal",
            "receivedDateTime": self._now(),
        }
        self.messages.append(msg)
        return {"status": "ok", "output": {"status": "accepted", "id": msg["id"]}}

    # --- Events ------------------------------------------------------------
    def list_events(self) -> Dict[str, Any]:
        events = sorted(self.events, key=lambda e: e["start"])
        return {"status": "ok", "output": {"value": [self._serialize_event(e) for e in events]}}

    # --- Contacts ----------------------------------------------------------
    def list_contacts(self) -> Dict[str, Any]:
        contacts = sorted(self.contacts, key=lambda c: c["displayName"])
        return {"status": "ok", "output": {"value": [self._serialize_contact(c) for c in contacts]}}



    def update_message(self, message_id: str, is_read: bool | None = None,
                       subject: str | None = None) -> Dict[str, Any]:
        _rule_apply(self)
        m = next((x for x in self.messages if x["id"] == message_id), None)
        if not m:
            return {"status": "failed", "output": f"Message {message_id} not found"}
        if is_read is not None:
            m["isRead"] = bool(is_read)
        if subject is not None:
            m["subject"] = subject
        return {"status": "ok", "output": self._serialize_message(m)}

    def delete_message(self, message_id: str) -> Dict[str, Any]:
        _rule_apply(self)
        idx = next((i for i, x in enumerate(self.messages) if x["id"] == message_id), None)
        if idx is None:
            return {"status": "failed", "output": f"Message {message_id} not found"}
        self.messages.pop(idx)
        return {"status": "ok", "output": {}}

if __name__ == "__main__":
    s = OutlookSession(seed=12)
    print(s.list_messages())
    print(s.list_contacts())
