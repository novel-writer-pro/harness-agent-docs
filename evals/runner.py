from __future__ import annotations

from pathlib import Path


def load_jsonl(path: str) -> list[str]:
    return Path(path).read_text(encoding="utf-8").splitlines()
