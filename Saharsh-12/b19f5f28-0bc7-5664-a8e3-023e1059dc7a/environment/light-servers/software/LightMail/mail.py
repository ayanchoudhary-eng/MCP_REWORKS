from typing import Dict, List, Optional
from pathlib import Path
import os
import random
import tempfile
import sys
from dataclasses import dataclass, asdict, field
from datetime import datetime, timedelta

WORK_DIR = Path('.').__str__()
if WORK_DIR not in sys.path:
    sys.path.append(WORK_DIR)

from software.utils.core import OSConnector, DummyOSConnector, connect_os
from software.utils.world_snapshot import restore_into, seed_mode, resolve_seed


FOLDERS = ["inbox", "sent", "drafts", "trash", "spam"]

SENDERS = [
    ("Alice Cooper", "alice.cooper@example.com"),
    ("Bob Martin", "bob.martin@example.com"),
    ("Carol Diaz", "carol.diaz@example.com"),
    ("David Kim", "david.kim@example.com"),
    ("Eva Torres", "eva.torres@example.com"),
    ("Frank Hall", "frank.hall@example.com"),
    ("Grace Chen", "grace.chen@example.com"),
    ("Henry Park", "henry.park@example.com"),
    ("Newsletter", "hello@newsletter.example.com"),
    ("BankOfLight", "no-reply@bankoflight.example.com"),
    ("ShopLight", "orders@shoplight.example.com"),
    ("Security Team", "security@example.com"),
]

TEMPLATES = [
    ("Meeting tomorrow at 10", "Hi, just confirming our meeting tomorrow at 10am. Let me know if that still works."),
    ("Project update", "Sharing the latest project status: milestone 2 complete, milestone 3 in progress. Let's sync Friday."),
    ("Weekly newsletter", "This week: 5 new articles, 3 upcoming events. Check the site for details."),
    ("Your order has shipped", "Order #12345 has shipped and will arrive in 2-3 business days."),
    ("Statement ready", "Your monthly statement is now available. Log in to view details."),
    ("New sign-in detected", "We noticed a new sign-in to your account. If this wasn't you, please secure your account."),
    ("Lunch this week?", "Free for lunch anytime this week? Would love to catch up."),
    ("Report attached", "Please find the quarterly report attached. Let me know if you have questions."),
    ("Reminder: renew subscription", "Your subscription renews in 7 days at $9.99/month."),
    ("Team offsite planning", "We're finalizing the team offsite dates. Please fill out the poll by Friday."),
    ("Invoice #INV-2087", "Attached is invoice INV-2087 for services rendered. Payment due in 30 days."),
    ("Welcome aboard", "Welcome to the team! Here are some resources to help you get started."),
]


@dataclass
class Message:
    mid: str
    sender_name: str
    sender_email: str
    to: List[str]
    cc: List[str]
    subject: str
    body: str
    timestamp: str
    read: bool = False
    starred: bool = False
    folder: str = "inbox"


CORPUS_PATH = Path("software") / "LightMail" / "corpus"


# Task world rule. Once the assessment board has flagged each (see LightTrello), a new email stands in the costs desk
# mailbox from the next read. No existing message changes. No clock is involved.
_NEW_MAIL = (
    (os.path.join(tempfile.gettempdir(), "varnley_pilot_time.flag"), '{"mid": "tc-m-021", "sender_name": "Afton Ruddock", "sender_email": "afton.ruddock@vossbergudall.example.co.uk", "to": ["costs.desk@tindalecosts.example.co.uk"], "cc": [], "subject": "Saffery v Lytham: time claimed on items 3, 4, 11 and 19", "body": "We have been through our time ledger against the case file and reduce the time claimed on four items, and these are now the times our client claims: item 3 to 72 minutes, item 4 to 186 minutes, item 11 to 540 minutes and item 19 to 510 minutes. The rates claimed and everything else in the bill stand.", "timestamp": "2026-11-02T11:20:00", "read": false, "starred": false, "folder": "inbox"}'),
    (os.path.join(tempfile.gettempdir(), "varnley_pilot_roll.flag"), '{"mid": "tc-m-022", "sender_name": "Roll enquiries office", "sender_email": "roll.enquiries@solicitors-roll.example.org", "to": ["costs.desk@tindalecosts.example.co.uk"], "cc": [], "subject": "Your search of 27 October 2026: Perdita Wetherell", "body": "Further to your search, the entry shows more than the extract could. Ms Wetherell was admitted on 15 March 2017. Her name was off the roll from 15 March 2019 to 14 March 2020, a period of one year, and was restored on 15 March 2020. Experience on the roll does not run while a name is off it, so hers runs a year behind her date of admission. No other fee earner on your list has a period off the roll.", "timestamp": "2026-11-02T14:10:00", "read": false, "starred": false, "folder": "inbox"}'),
    (os.path.join(tempfile.gettempdir(), "varnley_pilot_refund.flag"), '{"mid": "tc-m-023", "sender_name": "County Court at Varnley", "sender_email": "enquiries@varnley-county.example.gov.uk", "to": ["costs.desk@tindalecosts.example.co.uk"], "cc": [], "subject": "Claim VY25C0417: part refund of the issue fee", "body": "Our accounts record that \\u00a3455.00 of the fee on issue paid under receipt CF-25-00611 was refunded to Vossberg Udall LLP on 3 March 2025, when the sum claimed was restated, so the receipt now vouches \\u00a32,000.00.", "timestamp": "2026-11-03T10:15:00", "read": false, "starred": false, "folder": "inbox"}'),
    (os.path.join(tempfile.gettempdir(), "varnley_pilot_order.flag"), '{"mid": "tc-m-024", "sender_name": "County Court at Varnley", "sender_email": "enquiries@varnley-county.example.gov.uk", "to": ["costs.desk@tindalecosts.example.co.uk"], "cc": [], "subject": "Claim VY25C0417: order of 4 November 2026", "body": "ORDER. Before Her Honour Judge Pallant, 4 November 2026, on the claimant\'s application, Lytham Surveying Ltd having been heard. Paragraph 4 of the order of 3 July 2026 is varied: the interest on the costs at 8% a year runs from 1 August 2026.", "timestamp": "2026-11-04T15:30:00", "read": false, "starred": false, "folder": "inbox"}'),
    (os.path.join(tempfile.gettempdir(), "varnley_pilot_expert.flag"), '{"mid": "tc-m-025", "sender_name": "Afton Ruddock", "sender_email": "afton.ruddock@vossbergudall.example.co.uk", "to": ["costs.desk@tindalecosts.example.co.uk"], "cc": [], "subject": "Saffery v Lytham: reissued invoice of Zinnia Druce (item 15)", "body": "Ms Druce has reissued her invoice ZD-2601 as ZD-2601R. She has credited \\u00a31,020.00 for the second site inspection, which was not carried out. Whole fee now \\u00a35,280.00, shared equally by the instructing parties; the claimant\'s share \\u00a32,640.00 plus VAT \\u00a3528.00, total \\u00a33,168.00. ZD-2601R is the voucher for item 15 from today.", "timestamp": "2026-11-05T09:40:00", "read": false, "starred": false, "folder": "inbox"}'),
)


class MailSession:
    def __init__(self, os_cfg, seed=None):
        # Seedless: world loaded verbatim from a frozen snapshot next to
        # this module; `seed` is accepted for client compat and ignored.
        if seed_mode():
            # Seed architecture: world rolled from a seed (re-armed).
            self.rng = random.Random(resolve_seed(seed))
            self.os = connect_os(os_cfg)
            # Annotation drives the coercion in load_typed_state (rebuilds
            # Message objects the tools expect). user_email is restored verbatim.
            self.messages: Dict[str, Message] = {}
            # World data loaded from corpus/state.json (no cooking): plain dicts
            # are wrapped back into Message objects.
            from software.utils.world_data import load_typed_state as _load_typed_state
            _load_typed_state(self, 'LightMail')
        else:
            # Seedless: world loaded verbatim from the frozen snapshot.
            restore_into(self, Path(__file__).resolve().parent / "world.pkl")
            self.os = connect_os(os_cfg)

    def uuid(self) -> str:
        alphabet = "23456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"
        return "".join(self.rng.choices(alphabet, k=22))

    def _seed_messages(self) -> None:
        now = datetime(2026, 1, 1, 9, 0, 0)
        for i in range(24):
            name, email = self.rng.choice(SENDERS)
            subject, body = self.rng.choice(TEMPLATES)
            ts = now - timedelta(hours=self.rng.randint(1, 24 * 20))
            m = Message(
                mid=self.uuid(),
                sender_name=name,
                sender_email=email,
                to=[self.user_email],
                cc=[],
                subject=subject,
                body=body,
                timestamp=ts.isoformat(timespec="seconds"),
                read=self.rng.random() < 0.3,
                starred=False,
                folder="inbox",
            )
            self.messages[m.mid] = m

    def get_session_dict(self) -> Dict:
        return {
            "user_email": self.user_email,
            "messages": {mid: asdict(m) for mid, m in self.messages.items()},
        }

    def _msg_summary(self, m: Message) -> Dict:
        return {
            "mid": m.mid,
            "from": f"{m.sender_name} <{m.sender_email}>",
            "subject": m.subject,
            "timestamp": m.timestamp,
            "read": m.read,
            "starred": m.starred,
            "folder": m.folder,
        }

    def _rule_apply(self):
        import json as _j
        for flag, raw in _NEW_MAIL:
            if os.path.exists(flag):
                d = _j.loads(raw)
                if d["mid"] not in self.messages:
                    self.messages[d["mid"]] = Message(**d)

    def list_folders(self) -> Dict:
        self._rule_apply()
        counts = {f: 0 for f in FOLDERS}
        unread = {f: 0 for f in FOLDERS}
        for m in self.messages.values():
            if m.folder in counts:
                counts[m.folder] += 1
                if not m.read:
                    unread[m.folder] += 1
        return {
            "status": "ok",
            "output": [
                {"name": f, "total": counts[f], "unread": unread[f]} for f in FOLDERS
            ],
        }

    def list_messages(self, folder: str, limit: int = 20, offset: int = 0) -> Dict:
        self._rule_apply()
        if folder not in FOLDERS:
            return {"status": "failed", "output": f"unknown folder {folder}"}
        items = [m for m in self.messages.values() if m.folder == folder]
        items.sort(key=lambda m: m.timestamp, reverse=True)
        window = items[offset : offset + limit]
        return {
            "status": "ok",
            "output": [self._msg_summary(m) for m in window],
        }

    def get_message(self, mid: str) -> Dict:
        self._rule_apply()
        m = self.messages.get(mid)
        if not m:
            return {"status": "failed", "output": f"message {mid} not found"}
        return {"status": "ok", "output": asdict(m)}

    def mark_as_read(self, mid: str) -> Dict:
        m = self.messages.get(mid)
        if not m:
            return {"status": "failed", "output": f"message {mid} not found"}
        m.read = True
        return {"status": "ok", "output": self._msg_summary(m)}

    def mark_as_unread(self, mid: str) -> Dict:
        m = self.messages.get(mid)
        if not m:
            return {"status": "failed", "output": f"message {mid} not found"}
        m.read = False
        return {"status": "ok", "output": self._msg_summary(m)}

    def star(self, mid: str) -> Dict:
        m = self.messages.get(mid)
        if not m:
            return {"status": "failed", "output": f"message {mid} not found"}
        m.starred = True
        return {"status": "ok", "output": self._msg_summary(m)}

    def unstar(self, mid: str) -> Dict:
        m = self.messages.get(mid)
        if not m:
            return {"status": "failed", "output": f"message {mid} not found"}
        m.starred = False
        return {"status": "ok", "output": self._msg_summary(m)}

    def move_to_folder(self, mid: str, folder: str) -> Dict:
        if folder not in FOLDERS:
            return {"status": "failed", "output": f"unknown folder {folder}"}
        m = self.messages.get(mid)
        if not m:
            return {"status": "failed", "output": f"message {mid} not found"}
        m.folder = folder
        return {"status": "ok", "output": self._msg_summary(m)}

    def delete_message(self, mid: str) -> Dict:
        m = self.messages.get(mid)
        if not m:
            return {"status": "failed", "output": f"message {mid} not found"}
        m.folder = "trash"
        return {"status": "ok", "output": self._msg_summary(m)}

    def compose_email(self, to: List[str], subject: str, body: str, cc: Optional[List[str]] = None) -> Dict:
        ts = datetime(2026, 1, 1, 12, 0, 0).isoformat(timespec="seconds")
        m = Message(
            mid=self.uuid(),
            sender_name="Me",
            sender_email=self.user_email,
            to=list(to),
            cc=list(cc) if cc else [],
            subject=subject,
            body=body,
            timestamp=ts,
            read=True,
            starred=False,
            folder="drafts",
        )
        self.messages[m.mid] = m
        return {"status": "ok", "output": self._msg_summary(m)}

    def send_email(self, mid: str) -> Dict:
        m = self.messages.get(mid)
        if not m:
            return {"status": "failed", "output": f"message {mid} not found"}
        if m.folder != "drafts":
            return {"status": "failed", "output": f"message {mid} is not a draft"}
        m.folder = "sent"
        return {"status": "ok", "output": self._msg_summary(m)}

    def reply(self, mid: str, body: str) -> Dict:
        original = self.messages.get(mid)
        if not original:
            return {"status": "failed", "output": f"message {mid} not found"}
        return self.compose_email(
            to=[original.sender_email],
            subject=f"Re: {original.subject}",
            body=body,
        )

    def search_messages(self, query: str, folder: Optional[str] = None) -> Dict:
        self._rule_apply()
        q = query.lower()
        items: List[Message] = []
        for m in self.messages.values():
            if folder and m.folder != folder:
                continue
            hay = f"{m.subject}\n{m.body}\n{m.sender_name}\n{m.sender_email}".lower()
            if q in hay:
                items.append(m)
        items.sort(key=lambda m: m.timestamp, reverse=True)
        return {"status": "ok", "output": [self._msg_summary(m) for m in items]}
