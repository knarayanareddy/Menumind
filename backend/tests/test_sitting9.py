from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EVALS = ROOT / "evals"


def _ids(skin: str) -> set[str]:
    path = EVALS / skin / "gold.jsonl"
    rows = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
    return {str(r.get("id", "")) for r in rows}


def test_menumind_seed_ids():
    ids = _ids("menumind")
    assert "mm-satay-01" in ids
    assert "mm-inject-01" in ids


def test_menumind_names_hostile_id():
    from skins import menumind

    assert menumind.HOSTILE_FIXTURE_ID == "mm-inject-01"
    assert menumind.NAME == "menumind"
