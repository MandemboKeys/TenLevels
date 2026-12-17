"""Level 3 - Memory Match."""

from ..core.base_game import BaseGame
from ..core.registry import register

PAIRS = 8
MAX_MOVES = 22


@register(3)
class MemoryMatch(BaseGame):
    rules_params = {"pairs": PAIRS, "moves": MAX_MOVES}

    def setup(self) -> None:
        symbols = list(range(PAIRS)) * 2
        self._rng.shuffle(symbols)
        self._cards = symbols
        self._matched: set[int] = set()
        self._open: list[int] = []
        self._moves = 0
        self._pending = False  # two cards are face up and do not match

    @property
    def cards(self) -> list[int]:
        return list(self._cards)

    @property
    def moves(self) -> int:
        return self._moves

    @property
    def pending(self) -> bool:
        return self._pending

    def is_face_up(self, index: int) -> bool:
        return index in self._matched or index in self._open

    def flip(self, index: int) -> bool:
        """Turn a card up. Returns False when the click is ignored."""
        if not self.playing or self._pending or self.is_face_up(index):
            return False
        if not 0 <= index < len(self._cards):
            raise IndexError(index)
        self._open.append(index)
        if len(self._open) == 2:
            self._moves += 1
            a, b = self._open
            if self._cards[a] == self._cards[b]:
                self._matched.update(self._open)
                self._open.clear()
                self._score += 10
                if len(self._matched) == len(self._cards):
                    self._win()
            else:
                self._pending = True
        return True

    def resolve(self) -> None:
        """Turn a mismatched pair face down again (called by the UI after a delay)."""
        if self._pending:
            self._open.clear()
            self._pending = False
            if self._moves >= MAX_MOVES:
                self._lose()

    def hud(self) -> dict[str, object]:
        return {"hud.moves": f"{self._moves}/{MAX_MOVES}", "hud.pairs": f"{len(self._matched) // 2}/{PAIRS}"}
