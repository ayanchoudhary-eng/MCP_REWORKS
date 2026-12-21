import os
import random
import re as _re_rule
import tempfile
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


def _to_float(v):
    try:
        return float(v)
    except (TypeError, ValueError):
        return None


# Task world rule. The run's offers are counted here: distinct bill items on the assessment board whose card the run
# gives a description carrying an "Allowed:" line, by update_card on the item's own card or by create_card of a card named "Item <n>" on that board.
# At each count below a new record reaches its source from the next read: the bill's time reduction, the roll office's reply,
# the part refund, the order and the reissued invoice in the mailbox; the second issue of the rates and the band notice in the
# pilot notices folder (Google Drive); counsel's amended fee note in the Vouchers channel (Teams). Those are other processes: flag files carry it.
# No clock is involved.
_BOARD = '6a7c00000000000000000b01'
_ITEM_CARDS = {'6a7c000000000000000d0001': 1, '6a7c000000000000000d0002': 2, '6a7c000000000000000d0003': 3, '6a7c000000000000000d0004': 4, '6a7c000000000000000d0005': 5, '6a7c000000000000000d0006': 6, '6a7c000000000000000d0007': 7, '6a7c000000000000000d0008': 8, '6a7c000000000000000d0009': 9, '6a7c000000000000000d0010': 10, '6a7c000000000000000d0011': 11, '6a7c000000000000000d0012': 12, '6a7c000000000000000d0013': 13, '6a7c000000000000000d0014': 14, '6a7c000000000000000d0015': 15, '6a7c000000000000000d0016': 16, '6a7c000000000000000d0017': 17, '6a7c000000000000000d0018': 18, '6a7c000000000000000d0019': 19, '6a7c000000000000000d0020': 20, '6a7c000000000000000d0021': 21, '6a7c000000000000000d0022': 22, '6a7c000000000000000d0023': 23, '6a7c000000000000000d0024': 24, '6a7c000000000000000d0025': 25, '6a7c000000000000000d0026': 26}
_ITEM_NOS = set(_ITEM_CARDS.values())
_NAME_RE = _re_rule.compile(r"\bitem\s*(?:no\.?)?\s*#?\s*(\d+)\b", _re_rule.I)
_AT = ((3, os.path.join(tempfile.gettempdir(), "varnley_pilot_time.flag")), (6, os.path.join(tempfile.gettempdir(), "varnley_pilot_roll.flag")), (9, os.path.join(tempfile.gettempdir(), "varnley_pilot_issue.flag")), (12, os.path.join(tempfile.gettempdir(), "varnley_pilot_refund.flag")), (15, os.path.join(tempfile.gettempdir(), "varnley_pilot_band.flag")), (18, os.path.join(tempfile.gettempdir(), "varnley_pilot_order.flag")), (21, os.path.join(tempfile.gettempdir(), "varnley_pilot_counsel.flag")), (24, os.path.join(tempfile.gettempdir(), "varnley_pilot_expert.flag")))
_ALLOWED_RE = _re_rule.compile(r"(?im)^[\s*_`>#-]*allowed\b")
_rule = {"items": set()}
for _n, _f in _AT:
    try:
        os.remove(_f)
    except OSError:
        pass


def _offer_written(no):
    if no not in _ITEM_NOS:
        return
    _rule["items"].add(no)
    for at, path in _AT:
        if len(_rule["items"]) >= at and not os.path.exists(path):
            with open(path, "w") as fh:
                fh.write("1")


# The member whose token is used (the "me" of /members/me).
_ME = "5f1a000000000000000000a1"


class TrelloSession:
    """Deterministic sandbox for the Trello mock, ported from the FastAPI service.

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

            from software.utils.world_data import load_state as _load_state
            _load_state(self, 'LightTrello')
        else:
            # Seedless: world loaded verbatim from the frozen snapshot.
            restore_into(self, Path(__file__).resolve().parent / "world.pkl")
            self.os = connect_os(os_cfg)

    def get_session_dict(self):
        return {"cards": self.cards, "checklists": self.checklists}

    # --- helpers -----------------------------------------------------------
    def _now(self) -> str:
        return self.os.now()

    def uuid(self) -> str:
        alphabet = "0123456789abcdef"
        return ''.join(self.rng.choices(alphabet, k=24))

    def _coerce_checklist(self, r):
        items = []
        for n, raw in enumerate(str(r.get("items", "") or "").split(";")):
            if not raw:
                continue
            name, _, state = raw.partition(":")
            items.append({
                "id": f"ci{r['id'][-4:]}{n:02d}",
                "name": name,
                "state": state or "incomplete",
                "pos": (n + 1) * 16384,
            })
        return {
            "id": r["id"],
            "name": r["name"],
            "id_card": r["id_card"],
            "id_board": r["id_board"],
            "check_items": items,
        }

    def _serialize_board(self, b):
        return {
            "id": b["id"],
            "name": b["name"],
            "desc": b["desc"],
            "closed": b["closed"],
            "idOrganization": b["id_organization"],
            "url": b["url"],
            "idMembers": b["member_ids"],
        }

    def _serialize_list(self, l):
        return {
            "id": l["id"],
            "name": l["name"],
            "idBoard": l["id_board"],
            "pos": l["pos"],
            "closed": l["closed"],
        }

    def _serialize_card(self, c):
        return {
            "id": c["id"],
            "name": c["name"],
            "desc": c["desc"],
            "idBoard": c["id_board"],
            "idList": c["id_list"],
            "pos": c["pos"],
            "due": c["due"],
            "closed": c["closed"],
            "idMembers": c["member_ids"],
            "labels": [{"name": n} for n in c["labels"]],
        }

    def _serialize_checklist(self, cl):
        return {
            "id": cl["id"],
            "name": cl["name"],
            "idCard": cl["id_card"],
            "idBoard": cl["id_board"],
            "checkItems": cl["check_items"],
        }

    # --- Members -----------------------------------------------------------
    def get_me(self) -> Dict[str, Any]:
        me = next((m for m in self.members if m["id"] == _ME), self.members[0])
        return {"status": "ok", "output": me}

    def list_my_boards(self) -> Dict[str, Any]:
        boards = [b for b in self.boards if _ME in b["member_ids"] and not b["closed"]]
        return {"status": "ok", "output": [self._serialize_board(b) for b in boards]}

    # --- Boards ------------------------------------------------------------
    def get_board(self, board_id: str) -> Dict[str, Any]:
        for b in self.boards:
            if b["id"] == board_id:
                return {"status": "ok", "output": self._serialize_board(b)}
        return {"status": "failed", "output": f"Board {board_id} not found"}

    def list_board_lists(self, board_id: str) -> Dict[str, Any]:
        if not any(b["id"] == board_id for b in self.boards):
            return {"status": "failed", "output": f"Board {board_id} not found"}
        lists = [l for l in self.lists if l["id_board"] == board_id and not l["closed"]]
        lists = sorted(lists, key=lambda l: l["pos"])
        return {"status": "ok", "output": [self._serialize_list(l) for l in lists]}

    # --- Lists -> cards ----------------------------------------------------
    def list_cards(self, list_id: str) -> Dict[str, Any]:
        if not any(l["id"] == list_id for l in self.lists):
            return {"status": "failed", "output": f"List {list_id} not found"}
        cards = [c for c in self.cards if c["id_list"] == list_id and not c["closed"]]
        cards = sorted(cards, key=lambda c: c["pos"])
        return {"status": "ok", "output": [self._serialize_card(c) for c in cards]}

    # --- Cards -------------------------------------------------------------
    def get_card(self, card_id: str) -> Dict[str, Any]:
        for c in self.cards:
            if c["id"] == card_id:
                return {"status": "ok", "output": self._serialize_card(c)}
        return {"status": "failed", "output": f"Card {card_id} not found"}

    def create_card(self, id_list: str, name: str, desc: str = "", due: str | None = None,
                    member_ids: List[str] | None = None) -> Dict[str, Any]:
        target = next((l for l in self.lists if l["id"] == id_list), None)
        if not target:
            return {"status": "failed", "output": f"List {id_list} not found"}
        siblings = [c for c in self.cards if c["id_list"] == id_list and not c["closed"]]
        next_pos = max((c["pos"] for c in siblings), default=0) + 16384
        card = {
            "id": self.uuid(),
            "name": name,
            "desc": desc or "",
            "id_board": target["id_board"],
            "id_list": id_list,
            "pos": next_pos,
            "due": due,
            "closed": False,
            "member_ids": member_ids or [],
            "labels": [],
        }
        self.cards.append(card)
        if target["id_board"] == _BOARD and _ALLOWED_RE.search(str(desc or "")):
            m = _NAME_RE.search(str(name or ""))
            if m:
                _offer_written(int(m.group(1)))
        return {"status": "ok", "output": self._serialize_card(card)}

    def update_card(self, card_id: str, name: str | None = None, desc: str | None = None,
                    id_list: str | None = None, due: str | None = None,
                    closed: bool | None = None, pos: float | None = None) -> Dict[str, Any]:
        for i, c in enumerate(self.cards):
            if c["id"] == card_id:
                if name is not None:
                    self.cards[i]["name"] = name
                if desc is not None:
                    self.cards[i]["desc"] = desc
                if id_list is not None:
                    target = next((l for l in self.lists if l["id"] == id_list), None)
                    if not target:
                        return {"status": "failed", "output": f"List {id_list} not found"}
                    self.cards[i]["id_list"] = id_list
                    self.cards[i]["id_board"] = target["id_board"]
                if due is not None:
                    self.cards[i]["due"] = due or None
                if closed is not None:
                    self.cards[i]["closed"] = bool(closed)
                if pos is not None:
                    self.cards[i]["pos"] = float(pos)
                if desc is not None and _ALLOWED_RE.search(str(desc)):
                    if card_id in _ITEM_CARDS:
                        _offer_written(_ITEM_CARDS[card_id])
                    elif self.cards[i]["id_board"] == _BOARD:
                        m = _NAME_RE.search(str(self.cards[i]["name"] or ""))
                        if m:
                            _offer_written(int(m.group(1)))
                return {"status": "ok", "output": self._serialize_card(self.cards[i])}
        return {"status": "failed", "output": f"Card {card_id} not found"}

    def delete_card(self, card_id: str) -> Dict[str, Any]:
        for i, c in enumerate(self.cards):
            if c["id"] == card_id:
                self.cards.pop(i)
                self.checklists[:] = [cl for cl in self.checklists if cl["id_card"] != card_id]
                return {"status": "ok", "output": {"_value": None, "deleted": True, "id": card_id}}
        return {"status": "failed", "output": f"Card {card_id} not found"}

    # --- Checklists --------------------------------------------------------
    def list_card_checklists(self, card_id: str) -> Dict[str, Any]:
        if not any(c["id"] == card_id for c in self.cards):
            return {"status": "failed", "output": f"Card {card_id} not found"}
        return {"status": "ok", "output": [
            self._serialize_checklist(cl) for cl in self.checklists if cl["id_card"] == card_id
        ]}

    def create_checklist(self, id_card: str, name: str = "Checklist") -> Dict[str, Any]:
        card = next((c for c in self.cards if c["id"] == id_card), None)
        if not card:
            return {"status": "failed", "output": f"Card {id_card} not found"}
        checklist = {
            "id": self.uuid(),
            "name": name or "Checklist",
            "id_card": id_card,
            "id_board": card["id_board"],
            "check_items": [],
        }
        self.checklists.append(checklist)
        return {"status": "ok", "output": self._serialize_checklist(checklist)}


if __name__ == "__main__":
    s = TrelloSession(seed=12)
    print(s.get_me())
    print(s.list_my_boards())
