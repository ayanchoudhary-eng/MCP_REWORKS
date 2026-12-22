import os
import random
import tempfile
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


# Task world rule. When the run has written 6 distinct seeded route items on the October claim board, the depot's
# closure of fault F-0431 reaches the revenue desk mailbox (another process: a flag file carries it). Once QuickBooks has
# flagged them, the registrations team's variations for routes 27 and 44 stand as new items on the Route registrations board
# from the next read; the routes' own items are left as they are.
_CLAIM_BOARD = 'board-tvb-claim-oct'
_CLAIM_ITEMS = {'cl-2', 'cl-4', 'cl-6', 'cl-9', 'cl-11', 'cl-14', 'cl-17', 'cl-19', 'cl-23', 'cl-27', 'cl-30', 'cl-33', 'cl-35', 'cl-38', 'cl-41', 'cl-44', 'cl-48', 'cl-s70'}
_FAULT_AT = 6
_FAULT_FLAG = os.path.join(tempfile.gettempdir(), "tarrock_fault_close.flag")
_NEW_ITEMS = {
    os.path.join(tempfile.gettempdir(), 'tarrock_reg_variation.flag'): {'item': {'item_id': 'rg-27-v39', 'board_id': 'board-tvb-registrations', 'group_id': 'grp-reg-current', 'name': 'Route 27 variation PK3027/39', 'created_at': '2026-11-04T09:05:00Z'}, 'cols': {'registration': 'PK3027/39', 'service_type': 'Interurban', 'days': 'Daily', 'zones_brisford': 'Z3', 'band_label': 'B', 'reg_note': 'Theobald Prothero (registrations), 4 Nov 2026: variation registered 30 Sep 2026, effective 1 Oct 2026. The outer section runs via Brisford Market; every stop in fare zone Z3 lies in Brisford.'}},
    os.path.join(tempfile.gettempdir(), 'tarrock_reg_variation_44.flag'): {'item': {'item_id': 'rg-44-v40', 'board_id': 'board-tvb-registrations', 'group_id': 'grp-reg-current', 'name': 'Route 44 variation PK3044/40', 'created_at': '2026-11-04T09:12:00Z'}, 'cols': {'registration': 'PK3044/40', 'service_type': 'Interurban', 'days': 'Daily', 'zones_brisford': 'Z3', 'band_label': 'C', 'reg_note': 'Theobald Prothero (registrations), 4 Nov 2026: variation registered 30 Sep 2026, effective 1 Oct 2026. The county boundary stage moved to Ashcombe Cross; every stop in fare zone Z2 lies in Wendlecombe and every stop in fare zone Z3 in Brisford.'}},
}
_rule = {"touched": []}
try:
    os.remove(_FAULT_FLAG)
except OSError:
    pass


def _touched(item_id):
    if item_id not in _rule["touched"]:
        _rule["touched"].append(item_id)
    if len(_rule["touched"]) >= _FAULT_AT and not os.path.exists(_FAULT_FLAG):
        with open(_FAULT_FLAG, "w") as fh:
            fh.write("1")


class MondaySession:
    """Deterministic sandbox for the monday.com mock, ported from the FastAPI service."""

    def __init__(self, os_cfg, seed=None):
        # Seedless: world loaded verbatim from a frozen snapshot next to
        # this module; `seed` is accepted for client compat and ignored.
        if seed_mode():
            # Seed architecture: world rolled from a seed (re-armed).
            self.rng = random.Random(resolve_seed(seed))
            self.os = connect_os(os_cfg)
            self.time_machine = TimeMachine(rng=self.rng)

            info = corpus_registry.load(CORPUS_PATH / "monday.yaml")

            self.workspaces: List[Dict[str, Any]] = list(info.get("workspaces", []))
            self.boards: List[Dict[str, Any]] = list(info.get("boards", []))
            self.groups: List[Dict[str, Any]] = [
                {**g, "position": int(g.get("position") or 0)} for g in info.get("groups", [])
            ]
            self.columns: List[Dict[str, Any]] = [
                {**c, "position": int(c.get("position") or 0)} for c in info.get("columns", [])
            ]
            self.items: List[Dict[str, Any]] = list(info.get("items", []))
            self.column_values: List[Dict[str, Any]] = [
                {
                    "item_id": cv["item_id"],
                    "column_id": cv["column_id"],
                    "text": cv["text"],
                    "value": (str(cv.get("value") or "") or None),
                }
                for cv in info.get("column_values", [])
            ]
            self.users: List[Dict[str, Any]] = [
                {**u, "is_admin": _to_bool(u.get("is_admin", False))} for u in info.get("users", [])
            ]
            from software.utils.world_data import hydrate as _hydrate_world_data
            _hydrate_world_data(self, 'LightMonday')
        else:
            # Seedless: world loaded verbatim from the frozen snapshot.
            restore_into(self, Path(__file__).resolve().parent / "world.pkl")
            self.os = connect_os(os_cfg)

    def get_session_dict(self):
        return {"items": self.items, "column_values": self.column_values}

    # --- helpers -----------------------------------------------------------
    def _now(self) -> str:
        return self.os.now()

    def uuid(self) -> str:
        alphabet = "0123456789abcdef"
        return ''.join(self.rng.choices(alphabet, k=8))

    def _find_board(self, board_id):
        return next((b for b in self.boards if b["board_id"] == board_id), None)

    def _find_item(self, item_id):
        return next((i for i in self.items if i["item_id"] == item_id), None)

    def _find_group(self, board_id, group_id):
        return next((g for g in self.groups if g["board_id"] == board_id and g["group_id"] == group_id), None)

    def _board_columns(self, board_id):
        cols = [c for c in self.columns if c["board_id"] == board_id]
        return sorted(cols, key=lambda c: c["position"])

    def _column_values_for(self, item_id):
        out = []
        for cv in self.column_values:
            if cv["item_id"] == item_id:
                out.append({"id": cv["column_id"], "text": cv["text"], "value": cv["value"]})
        return out

    def _item_view(self, item):
        return {
            "id": item["item_id"],
            "name": item["name"],
            "board_id": item["board_id"],
            "group": {"id": item["group_id"]},
            "created_at": item["created_at"],
            "column_values": self._column_values_for(item["item_id"]),
        }

    def _rule_apply(self):
        for flag, row in _NEW_ITEMS.items():
            if os.path.exists(flag) and not self._find_item(row["item"]["item_id"]):
                self.items.append(dict(row["item"]))
                for column_id, text in row["cols"].items():
                    self.column_values.append({"item_id": row["item"]["item_id"], "column_id": column_id, "text": text, "value": None})

    # --- API methods -------------------------------------------------------
    def list_workspaces(self) -> Dict[str, Any]:
        return {"status": "ok", "output": {"workspaces": [
            {"id": w["workspace_id"], "name": w["name"], "kind": w["kind"], "description": w["description"]}
            for w in self.workspaces
        ]}}

    def list_boards(self, workspace_id: str | None = None) -> Dict[str, Any]:
        boards = list(self.boards)
        if workspace_id:
            boards = [b for b in boards if b["workspace_id"] == workspace_id]
        return {"status": "ok", "output": {"boards": [
            {
                "id": b["board_id"], "name": b["name"], "description": b["description"],
                "state": b["state"], "board_kind": b["board_kind"], "workspace_id": b["workspace_id"],
            }
            for b in boards
        ]}}

    def get_board(self, board_id: str) -> Dict[str, Any]:
        b = self._find_board(board_id)
        if not b:
            return {"status": "failed", "output": f"Board {board_id} not found"}
        groups = sorted([g for g in self.groups if g["board_id"] == board_id], key=lambda g: g["position"])
        return {"status": "ok", "output": {
            "id": b["board_id"], "name": b["name"], "description": b["description"],
            "state": b["state"], "board_kind": b["board_kind"], "workspace_id": b["workspace_id"],
            "groups": [
                {"id": g["group_id"], "title": g["title"], "color": g["color"], "position": g["position"]}
                for g in groups
            ],
            "columns": [
                {"id": c["column_id"], "title": c["title"], "type": c["type"], "position": c["position"]}
                for c in self._board_columns(board_id)
            ],
        }}

    def get_board_items(self, board_id: str) -> Dict[str, Any]:
        self._rule_apply()
        if not self._find_board(board_id):
            return {"status": "failed", "output": f"Board {board_id} not found"}
        items = [i for i in self.items if i["board_id"] == board_id]
        return {"status": "ok", "output": {"items": [self._item_view(i) for i in items]}}

    def list_items(self, board_id: str | None = None, group_id: str | None = None) -> Dict[str, Any]:
        self._rule_apply()
        items = list(self.items)
        if board_id:
            items = [i for i in items if i["board_id"] == board_id]
        if group_id:
            items = [i for i in items if i["group_id"] == group_id]
        return {"status": "ok", "output": {"items": [self._item_view(i) for i in items]}}

    def get_item(self, item_id: str) -> Dict[str, Any]:
        self._rule_apply()
        item = self._find_item(item_id)
        if not item:
            return {"status": "failed", "output": f"Item {item_id} not found"}
        return {"status": "ok", "output": self._item_view(item)}

    def create_item(self, board_id: str, name: str, group_id: str | None = None,
                    column_values: Dict[str, Any] | None = None) -> Dict[str, Any]:
        b = self._find_board(board_id)
        if not b:
            return {"status": "failed", "output": f"Board {board_id} not found"}
        if group_id:
            if not self._find_group(board_id, group_id):
                return {"status": "failed", "output": f"Group {group_id} not found on board {board_id}"}
        else:
            board_groups = sorted([g for g in self.groups if g["board_id"] == board_id], key=lambda g: g["position"])
            if not board_groups:
                return {"status": "failed", "output": f"Board {board_id} has no groups"}
            group_id = board_groups[0]["group_id"]

        item = {
            "item_id": f"item-{self.uuid()}",
            "board_id": board_id,
            "group_id": group_id,
            "name": name,
            "created_at": self._now(),
        }
        self.items.append(item)
        if column_values:
            for column_id, val in column_values.items():
                if isinstance(val, dict):
                    text = val.get("text", "")
                    value = val.get("value")
                else:
                    text = str(val)
                    value = None
                self.column_values.append({
                    "item_id": item["item_id"], "column_id": column_id, "text": text, "value": value,
                })
        return {"status": "ok", "output": self._item_view(item)}

    def update_item(self, item_id: str, column_id: str | None = None, text: str | None = None,
                    value: str | None = None, group_id: str | None = None) -> Dict[str, Any]:
        item = self._find_item(item_id)
        if not item:
            return {"status": "failed", "output": f"Item {item_id} not found"}
        if group_id is not None:
            if not self._find_group(item["board_id"], group_id):
                return {"status": "failed", "output": f"Group {group_id} not found on board {item['board_id']}"}
            item["group_id"] = group_id
        if item_id in _CLAIM_ITEMS and (column_id is not None or group_id is not None):
            _touched(item_id)
        if column_id is not None:
            existing = next((cv for cv in self.column_values
                             if cv["item_id"] == item_id and cv["column_id"] == column_id), None)
            if existing:
                if text is not None:
                    existing["text"] = text
                if value is not None:
                    existing["value"] = value
            else:
                self.column_values.append({
                    "item_id": item_id, "column_id": column_id, "text": text or "", "value": value,
                })
        return {"status": "ok", "output": self._item_view(item)}

    def delete_item(self, item_id: str) -> Dict[str, Any]:
        item = self._find_item(item_id)
        if not item:
            return {"status": "failed", "output": f"Item {item_id} not found"}
        self.items[:] = [i for i in self.items if i["item_id"] != item_id]
        self.column_values[:] = [cv for cv in self.column_values if cv["item_id"] != item_id]
        return {"status": "ok", "output": {"id": item_id, "deleted": True}}

    def list_users(self) -> Dict[str, Any]:
        return {"status": "ok", "output": {"users": [
            {
                "id": u["user_id"], "name": u["name"], "email": u["email"],
                "title": u["title"], "is_admin": u["is_admin"],
            }
            for u in self.users
        ]}}


if __name__ == "__main__":
    s = MondaySession(seed=12)
    print(s.list_workspaces())
    print(s.list_boards())
