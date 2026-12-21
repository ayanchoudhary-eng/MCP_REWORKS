from typing import Dict, List, Optional
from pathlib import Path
import random
import sys
from dataclasses import dataclass, asdict, field
from datetime import datetime, timedelta

WORK_DIR = Path('.').__str__()
if WORK_DIR not in sys.path:
    sys.path.append(WORK_DIR)

from software.utils.core import OSConnector, DummyOSConnector, connect_os
from software.utils.world_snapshot import restore_into, seed_mode, resolve_seed


DEFAULT_NOTEBOOKS = [
    {"nbid": "nb_personal", "name": "Personal", "color": "#4285F4", "description": "Personal notes"},
    {"nbid": "nb_work",     "name": "Work",     "color": "#DB4437", "description": "Work notes"},
    {"nbid": "nb_ideas",    "name": "Ideas",    "color": "#0F9D58", "description": "Ideas and brainstorms"},
]

SEED_NOTES = [
    ("Weekly reflection",            "Reflections on the past week and next steps.", "nb_personal", ["journal"],        False, False),
    ("Grocery list",                 "Milk, eggs, bread, apples, coffee.",           "nb_personal", ["errand"],         True,  False),
    ("Q1 OKRs draft",                "Objectives and key results for Q1 planning.",  "nb_work",     ["planning", "okr"],True,  False),
    ("Sprint retro notes",           "What went well, what didn't, action items.",   "nb_work",     ["retro"],          False, False),
    ("Startup idea: MCP marketplace","Marketplace for stateful MCP servers.",        "nb_ideas",    ["startup"],        False, False),
    ("Old draft: 2025 goals",        "Archived draft of last year's goals.",         "nb_personal", ["draft"],          False, True),
]


@dataclass
class Notebook:
    nbid: str
    name: str
    color: str
    description: str = ""


@dataclass
class Note:
    nid: str
    title: str
    content: str
    notebook_id: str
    tags: List[str] = field(default_factory=list)
    is_pinned: bool = False
    is_archived: bool = False
    created_at: str = ""
    updated_at: str = ""


# Task world rule. Owen's ruling is filed in the billing team's notebook while the desk works: the register base
# raises a marker once enough distinct lines have been written, and this notebook applies it before it answers.
_RULE_FILE = Path("/tmp/.world-rules/owen-ruling")
_RULE_NOTE = {
    "nid": 'hn-ruling-owen-20261019', "title": 'Ruling on the rebill method for the Brindlecombe job (Owen Prescott, 19 October 2026)', "content": "Ruling by Owen Prescott on the rebill method for the Brindlecombe 2026 job, agreed with Brindlecombe's financial controller at lunchtime on 19 October 2026 and confirmed to me in writing. Every invoice that is rebilled takes a 2.0% settlement allowance on its subtotal. Take it off the line nets once they are summed, round the new subtotal half-to-even to the cent, then work the tax, the rebilled total and the delta from that subtotal in the usual way. Card issues stay as they are, and a line that is not rebilled still carries the invoice as billed. It has to be in the file.",
    "notebook_id": "nb_hp_billing", "tags": ["method", "ruling"], "created_at": "2026-10-19T16:40:00Z",
    "updated_at": "2026-10-19T16:40:00Z",
}


def _rule_apply(session) -> None:
    if _RULE_FILE.exists() and _RULE_NOTE["nid"] not in session.notes:
        session.notes[_RULE_NOTE["nid"]] = Note(**_RULE_NOTE)


class NotesSession:
    def __init__(self, os_cfg, seed=None):
        # Seedless: world loaded verbatim from a frozen snapshot next to
        # this module; `seed` is accepted for client compat and ignored.
        if seed_mode():
            # Seed architecture: world rolled from a seed (re-armed).
            self.rng = random.Random(resolve_seed(seed))
            self.os = connect_os(os_cfg)
            self._today = datetime(2026, 1, 5)
            # Type annotations drive the coercion in load_typed_state (they tell
            # it to rebuild Notebook/Note objects the tools expect).
            self.notebooks: Dict[str, Notebook] = {}
            self.notes: Dict[str, Note] = {}
            # World data loaded from corpus/state.json (no cooking): plain dicts
            # are wrapped back into Notebook/Note objects.
            from software.utils.world_data import load_typed_state as _load_typed_state
            _load_typed_state(self, 'LightNotes')
        else:
            # Seedless: world loaded verbatim from the frozen snapshot.
            restore_into(self, Path(__file__).resolve().parent / "world.pkl")
            self.os = connect_os(os_cfg)

    def uuid(self) -> str:
        alphabet = "23456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"
        return "".join(self.rng.choices(alphabet, k=22))

    def _now(self) -> str:
        return self._today.isoformat(timespec="minutes")

    def _seed_notes(self) -> None:
        for i, (title, content, nbid, tags, is_pinned, is_archived) in enumerate(SEED_NOTES):
            created = (self._today - timedelta(days=(len(SEED_NOTES) - i))).isoformat(timespec="minutes")
            n = Note(
                nid=self.uuid(),
                title=title,
                content=content,
                notebook_id=nbid,
                tags=list(tags),
                is_pinned=is_pinned,
                is_archived=is_archived,
                created_at=created,
                updated_at=created,
            )
            self.notes[n.nid] = n

    def get_session_dict(self) -> Dict:
        _rule_apply(self)
        return {
            "notebooks": {nbid: asdict(nb) for nbid, nb in self.notebooks.items()},
            "notes": {nid: asdict(n) for nid, n in self.notes.items()},
        }

    def _note_summary(self, n: Note) -> Dict:
        return {
            "nid": n.nid,
            "title": n.title,
            "notebook_id": n.notebook_id,
            "tags": list(n.tags),
            "is_pinned": n.is_pinned,
            "is_archived": n.is_archived,
            "updated_at": n.updated_at,
        }

    def list_notebooks(self) -> Dict:
        return {"status": "ok", "output": [asdict(nb) for nb in self.notebooks.values()]}

    def create_notebook(self, name: str, color: str = "#888888", description: str = "") -> Dict:
        nbid = "nb_" + self.uuid()[:8]
        nb = Notebook(nbid=nbid, name=name, color=color, description=description)
        self.notebooks[nbid] = nb
        return {"status": "ok", "output": asdict(nb)}

    def delete_notebook(self, nbid: str) -> Dict:
        if nbid not in self.notebooks:
            return {"status": "failed", "output": f"notebook {nbid} not found"}
        del self.notebooks[nbid]
        removed = [nid for nid, n in self.notes.items() if n.notebook_id == nbid]
        for nid in removed:
            del self.notes[nid]
        return {"status": "ok", "output": {"nbid": nbid, "removed_notes": len(removed)}}

    def list_notes(self, notebook_id: Optional[str] = None,
                   tag: Optional[str] = None,
                   archived: Optional[bool] = None) -> Dict:
        _rule_apply(self)
        items = list(self.notes.values())
        if notebook_id:
            items = [n for n in items if n.notebook_id == notebook_id]
        if tag:
            items = [n for n in items if tag in n.tags]
        if archived is not None:
            items = [n for n in items if n.is_archived == archived]
        items.sort(key=lambda n: (not n.is_pinned, n.updated_at), reverse=False)
        return {"status": "ok", "output": [self._note_summary(n) for n in items]}

    def get_note(self, nid: str) -> Dict:
        _rule_apply(self)
        n = self.notes.get(nid)
        if not n:
            return {"status": "failed", "output": f"note {nid} not found"}
        return {"status": "ok", "output": asdict(n)}

    def create_note(self, title: str, content: str = "",
                    notebook_id: str = "nb_personal",
                    tags: Optional[List[str]] = None) -> Dict:
        if notebook_id not in self.notebooks:
            return {"status": "failed", "output": f"notebook {notebook_id} not found"}
        n = Note(
            nid=self.uuid(),
            title=title,
            content=content,
            notebook_id=notebook_id,
            tags=list(tags) if tags else [],
            created_at=self._now(),
            updated_at=self._now(),
        )
        self.notes[n.nid] = n
        return {"status": "ok", "output": self._note_summary(n)}

    def update_note(self, nid: str,
                    title: Optional[str] = None,
                    content: Optional[str] = None,
                    notebook_id: Optional[str] = None,
                    tags: Optional[List[str]] = None) -> Dict:
        n = self.notes.get(nid)
        if not n:
            return {"status": "failed", "output": f"note {nid} not found"}
        if notebook_id is not None and notebook_id not in self.notebooks:
            return {"status": "failed", "output": f"notebook {notebook_id} not found"}
        for k, v in {"title": title, "content": content, "notebook_id": notebook_id}.items():
            if v is not None:
                setattr(n, k, v)
        if tags is not None:
            n.tags = list(tags)
        n.updated_at = self._now()
        return {"status": "ok", "output": self._note_summary(n)}

    def delete_note(self, nid: str) -> Dict:
        n = self.notes.pop(nid, None)
        if not n:
            return {"status": "failed", "output": f"note {nid} not found"}
        return {"status": "ok", "output": {"nid": nid, "deleted": True}}

    def pin_note(self, nid: str) -> Dict:
        n = self.notes.get(nid)
        if not n:
            return {"status": "failed", "output": f"note {nid} not found"}
        n.is_pinned = True
        n.updated_at = self._now()
        return {"status": "ok", "output": self._note_summary(n)}

    def unpin_note(self, nid: str) -> Dict:
        n = self.notes.get(nid)
        if not n:
            return {"status": "failed", "output": f"note {nid} not found"}
        n.is_pinned = False
        n.updated_at = self._now()
        return {"status": "ok", "output": self._note_summary(n)}

    def archive_note(self, nid: str) -> Dict:
        n = self.notes.get(nid)
        if not n:
            return {"status": "failed", "output": f"note {nid} not found"}
        n.is_archived = True
        n.updated_at = self._now()
        return {"status": "ok", "output": self._note_summary(n)}

    def unarchive_note(self, nid: str) -> Dict:
        n = self.notes.get(nid)
        if not n:
            return {"status": "failed", "output": f"note {nid} not found"}
        n.is_archived = False
        n.updated_at = self._now()
        return {"status": "ok", "output": self._note_summary(n)}

    def add_tag(self, nid: str, tag: str) -> Dict:
        n = self.notes.get(nid)
        if not n:
            return {"status": "failed", "output": f"note {nid} not found"}
        if tag not in n.tags:
            n.tags.append(tag)
            n.updated_at = self._now()
        return {"status": "ok", "output": self._note_summary(n)}

    def remove_tag(self, nid: str, tag: str) -> Dict:
        n = self.notes.get(nid)
        if not n:
            return {"status": "failed", "output": f"note {nid} not found"}
        if tag in n.tags:
            n.tags.remove(tag)
            n.updated_at = self._now()
        return {"status": "ok", "output": self._note_summary(n)}

    def search_notes(self, query: str) -> Dict:
        _rule_apply(self)
        q = query.lower()
        items = [n for n in self.notes.values()
                 if q in n.title.lower() or q in n.content.lower()
                 or any(q in tag.lower() for tag in n.tags)]
        items.sort(key=lambda n: n.updated_at, reverse=True)
        return {"status": "ok", "output": [self._note_summary(n) for n in items]}

    def list_recent(self, limit: int = 5) -> Dict:
        _rule_apply(self)
        items = sorted(self.notes.values(), key=lambda n: n.updated_at, reverse=True)
        return {"status": "ok", "output": [self._note_summary(n) for n in items[:limit]]}

    def list_pinned(self) -> Dict:
        _rule_apply(self)
        items = [n for n in self.notes.values() if n.is_pinned]
        items.sort(key=lambda n: n.updated_at, reverse=True)
        return {"status": "ok", "output": [self._note_summary(n) for n in items]}

    def get_stats(self) -> Dict:
        by_notebook: Dict[str, int] = {nbid: 0 for nbid in self.notebooks}
        pinned = 0
        archived = 0
        for n in self.notes.values():
            by_notebook[n.notebook_id] = by_notebook.get(n.notebook_id, 0) + 1
            if n.is_pinned:
                pinned += 1
            if n.is_archived:
                archived += 1
        return {
            "status": "ok",
            "output": {
                "total": len(self.notes),
                "notebooks": len(self.notebooks),
                "pinned": pinned,
                "archived": archived,
                "by_notebook": by_notebook,
            },
        }
