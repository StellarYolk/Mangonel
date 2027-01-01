import json
from pathlib import Path

_TABLE = json.loads((Path(__file__).parent / ("aliases.json")).read_text(encoding="utf-8"))
ALIAS_VERSION = _TABLE["version"]

def _clean(name: str) -> str:
    return " ".join(name.lower().split())

_LOOKUP: dict[str, str] = {}
for skill_id, info in _TABLE["skills"].items():
    for name in (skill_id, info["label"], *info["aliases"]):
        key = _clean(name)
        if _LOOKUP.setdefault(key, skill_id) != skill_id:
            raise ValueError(f"{name!r} points to both {_LOOKUP[key]} and {skill_id}")

def normalize(name: str) -> str | None:
    return _LOOKUP.get(_clean(name))