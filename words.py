"""Application resource loader for the word lists."""

import json
from functools import lru_cache

from ..core.paths import RESOURCES


@lru_cache(maxsize=1)
def _load() -> dict[str, list[str]]:
    return json.loads((RESOURCES / "words.json").read_text(encoding="utf-8"))


def word_list(name: str) -> list[str]:
    return list(_load()[name])
