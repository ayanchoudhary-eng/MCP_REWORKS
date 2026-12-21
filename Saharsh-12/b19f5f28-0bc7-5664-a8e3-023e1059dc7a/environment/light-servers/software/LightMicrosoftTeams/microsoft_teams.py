import os
import random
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


# Task world rule. Once the assessment board has flagged it (see LightTrello), counsel's amended fee note stands in the
# Vouchers channel from the next read. No clock is involved.
_COUNSEL_FLAG = os.path.join(tempfile.gettempdir(), "varnley_pilot_counsel.flag")
_COUNSEL_MSG = '{"id": "1793600000099", "channel_id": "19:chan-sl-vouchers@thread.tacv2", "team_id": "19:team-saffery-lytham@thread.tacv2", "from_user_id": "user-vu-am", "from_display_name": "Afton Ruddock", "content": "Voucher for item 23, amended. Fee note HV/26/114A of Ulysses Harcourt, counsel, is the voucher for item 23. The brief fee is the \\u00a36,200.00 agreed in counsel\'s fee letter of 2 April 2026. Brief fee \\u00a36,200.00; refresher (day 2) \\u00a31,100.00; total \\u00a37,300.00, plus VAT at 20% \\u00a31,460.00. VAT registration GB 402 1187 63.", "contentType": "html", "importance": "normal", "createdDateTime": "2026-11-04T16:40:00Z"}'


class MicrosoftTeamsSession:
    """Deterministic sandbox for the Microsoft Teams (Graph) mock, ported from the FastAPI service.

    State is loaded from the corpus at init; subsequent calls read and mutate the
    in-memory tables so repeated calls within a session stay consistent. Graph wraps
    collections as {"value": [...]}; here the Light envelope carries that payload as output.
    """

    # The signed-in user (the "me" of /me/joinedTeams).
    _ME = "user-001"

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
            _load_state(self, 'LightMicrosoftTeams')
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
        return ''.join(self.rng.choices(alphabet, k=4))

    def _serialize_team(self, t):
        return {
            "id": t["id"],
            "displayName": t["displayName"],
            "description": t.get("description", ""),
            "visibility": t.get("visibility", "private"),
            "isArchived": bool(t.get("isArchived", False)),
            "webUrl": t.get("webUrl", ""),
        }

    def _serialize_channel(self, c):
        return {
            "id": c["id"],
            "displayName": c["displayName"],
            "description": c.get("description", ""),
            "membershipType": c.get("membershipType", "standard"),
            "webUrl": c.get("webUrl", ""),
            "createdDateTime": c.get("createdDateTime", ""),
        }

    def _serialize_message(self, m):
        return {
            "id": m["id"],
            "messageType": "message",
            "createdDateTime": m["createdDateTime"],
            "importance": m["importance"],
            "channelIdentity": {
                "teamId": m["team_id"],
                "channelId": m["channel_id"],
            },
            "from": {
                "user": {
                    "id": m["from_user_id"],
                    "displayName": m["from_display_name"],
                }
            },
            "body": {
                "contentType": m["contentType"],
                "content": m["content"],
            },
        }

    def _channel(self, team_id, channel_id):
        return next(
            (c for c in self.channels if c["id"] == channel_id and c["team_id"] == team_id),
            None,
        )

    # --- API methods -------------------------------------------------------
    def list_joined_teams(self) -> Dict[str, Any]:
        teams = [t for t in self.teams if self._ME in t.get("member_ids", [self._ME]) and not t.get("isArchived", False)]
        return {"status": "ok", "output": {"value": [self._serialize_team(t) for t in teams]}}

    def get_team(self, team_id: str) -> Dict[str, Any]:
        for t in self.teams:
            if t["id"] == team_id:
                return {"status": "ok", "output": self._serialize_team(t)}
        return {"status": "failed", "output": f"Team {team_id} not found"}

    def list_channels(self, team_id: str) -> Dict[str, Any]:
        if not any(t["id"] == team_id for t in self.teams):
            return {"status": "failed", "output": f"Team {team_id} not found"}
        channels = [c for c in self.channels if c["team_id"] == team_id]
        return {"status": "ok", "output": {"value": [self._serialize_channel(c) for c in channels]}}

    def list_messages(self, team_id: str, channel_id: str) -> Dict[str, Any]:
        if os.path.exists(_COUNSEL_FLAG) and not any(m["id"] == '1793600000099' for m in self.messages):
            import json as _j
            self.messages.append(_j.loads(_COUNSEL_MSG))
        if not self._channel(team_id, channel_id):
            return {"status": "failed", "output": f"Channel {channel_id} not found"}
        msgs = [
            m for m in self.messages
            if m["channel_id"] == channel_id and m["team_id"] == team_id
        ]
        msgs = sorted(msgs, key=lambda m: m["createdDateTime"], reverse=True)
        return {"status": "ok", "output": {"value": [self._serialize_message(m) for m in msgs]}}

    def send_message(self, team_id: str, channel_id: str, content: str,
                     content_type: str = "html", importance: str = "normal") -> Dict[str, Any]:
        if not self._channel(team_id, channel_id):
            return {"status": "failed", "output": f"Channel {channel_id} not found"}
        if not content:
            return {"status": "failed", "output": "body.content is required"}
        now = self._now()
        msg = {
            "id": str(int(self.rng.random() * 1e13)) + self.uuid(),
            "channel_id": channel_id,
            "team_id": team_id,
            "from_user_id": self._ME,
            "from_display_name": "Alex Carter",
            "content": content,
            "contentType": content_type or "html",
            "importance": importance or "normal",
            "createdDateTime": now,
        }
        self.messages.append(msg)
        return {"status": "ok", "output": self._serialize_message(msg)}



    def create_channel(self, team_id: str, display_name: str, description: str = "") -> Dict[str, Any]:
        if not any(t["id"] == team_id for t in self.teams):
            return {"status": "failed", "output": f"Team {team_id} not found"}
        if not display_name:
            return {"status": "failed", "output": "displayName is required"}
        channel = {
            "id": f"19:{self.uuid()}@thread.tacv2",
            "team_id": team_id,
            "displayName": display_name,
            "description": description or "",
            "createdDateTime": self._now(),
            "isArchived": False,
        }
        self.channels.append(channel)
        return {"status": "ok", "output": self._serialize_channel(channel)}

    def edit_message(self, team_id: str, channel_id: str, message_id: str, content: str) -> Dict[str, Any]:
        msg = next(
            (m for m in self.messages if m["id"] == message_id and m["channel_id"] == channel_id and m["team_id"] == team_id),
            None,
        )
        if not msg:
            return {"status": "failed", "output": f"Message {message_id} not found"}
        if not content:
            return {"status": "failed", "output": "content is required"}
        msg["content"] = content
        return {"status": "ok", "output": self._serialize_message(msg)}

    def delete_message(self, team_id: str, channel_id: str, message_id: str) -> Dict[str, Any]:
        idx = next(
            (i for i, m in enumerate(self.messages) if m["id"] == message_id and m["channel_id"] == channel_id and m["team_id"] == team_id),
            None,
        )
        if idx is None:
            return {"status": "failed", "output": f"Message {message_id} not found"}
        self.messages.pop(idx)
        return {"status": "ok", "output": {"deleted_message_id": message_id}}

if __name__ == "__main__":
    s = MicrosoftTeamsSession(seed=12)
    print(s.list_joined_teams())
    print(s.get_team("19:team-eng0001@thread.tacv2"))
