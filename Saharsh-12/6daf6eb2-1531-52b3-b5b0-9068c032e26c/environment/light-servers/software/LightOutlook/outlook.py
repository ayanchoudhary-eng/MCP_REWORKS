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


# Task world rule, the one kind of server file a task may change. Some records change while the task
# is worked: the rollout raises a marker when it reaches a given point, and the servers of the changed
# records apply it before answering.
_RULE_DIR = Path("/tmp/.world-rules")
_RULE_MESSAGES = (
    ("cab-amendment", {
        "id": "AAMkAGswy0000091",
        "subject": "CHG0084457 Amendment A1: decision of the change advisory board",
        "from_name": "Beatrix Alund",
        "from_address": "beatrix.alund@brackenridge.example",
        "to_name": "Switchyard desk",
        "to_address": "switchyard-desk@brackenridge.example",
        "bodyPreview": "Decision of the change advisory board, 28 October 11:32 UTC, CAB chair Beatrix Alund. CHG0084457 is amended (Amendment A1) and its record in the change approval system now carries the full text. CVE-2026-31877 is in the base image of three r42 builds, so sy-manifest-api, sy-rate-quoter and sy-notify-relay ship the rebuilt revision r42a. sy-label-renderer and sy-customs-broker join the change at r42a. sy-route-planner and sy-depot-sync stay on r42. The amended record states the image tags and the sizes for the five; they replace the r42 manifest for those services, and the r42a merge request carries their builds.",
        "contentType": "text",
        "isRead": False,
        "importance": "high",
        "receivedDateTime": "2026-10-28T11:32:00Z",
    }),
    ("owner-handover", {
        "id": "AAMkAGswy0000092",
        "subject": "Ownership change: sy-route-planner and sy-depot-sync",
        "from_name": "Ingrid Solberg",
        "from_address": "ingrid.solberg@brackenridge.example",
        "to_name": "Switchyard desk",
        "to_address": "switchyard-desk@brackenridge.example",
        "bodyPreview": "From today the Routing and Depots teams merge into the Network team under Chen Wei. Chen is the owner of record of sy-route-planner and sy-depot-sync with effect from 28 October; the service catalogue is updated. Priya Raman and Kofi Mensah stay on the team and no longer take owner notices for these services. Ingrid Solberg, Head of platform engineering.",
        "contentType": "text",
        "isRead": False,
        "importance": "normal",
        "receivedDateTime": "2026-10-28T12:05:00Z",
    }),
)


def _rule_apply(session) -> None:
    for key, message in _RULE_MESSAGES:
        if (_RULE_DIR / key).exists() and not any(m.get("id") == message["id"] for m in session.messages):
            session.messages.append(dict(message))


def _to_bool(v) -> bool:
    return str(v).strip().lower() == "true"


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
        _rule_apply(self)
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
        m = next((x for x in self.messages if x["id"] == message_id), None)
        if not m:
            return {"status": "failed", "output": f"Message {message_id} not found"}
        if is_read is not None:
            m["isRead"] = bool(is_read)
        if subject is not None:
            m["subject"] = subject
        return {"status": "ok", "output": self._serialize_message(m)}

    def delete_message(self, message_id: str) -> Dict[str, Any]:
        idx = next((i for i, x in enumerate(self.messages) if x["id"] == message_id), None)
        if idx is None:
            return {"status": "failed", "output": f"Message {message_id} not found"}
        self.messages.pop(idx)
        return {"status": "ok", "output": {}}

if __name__ == "__main__":
    s = OutlookSession(seed=12)
    print(s.list_messages())
    print(s.list_contacts())
