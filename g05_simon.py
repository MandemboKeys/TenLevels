"""Level 5 - Simon Says (repeat the growing colour sequence)."""

from ..core.base_game import BaseGame
from ..core.registry import register

COLORS = 4
START_LENGTH = 3
TARGET_LENGTH = 8
LIVES = 2


@register(5)
class SimonSays(BaseGame):
    rules_params = {"length": TARGET_LENGTH, "lives": LIVES}

    def setup(self) -> None:
        self._sequence = [self._rng.randrange(COLORS) for _ in range(START_LENGTH)]
        self._pos = 0
        self._lives = LIVES

    @property
    def sequence(self) -> list[int]:
        return list(self._sequence)

    @property
    def lives(self) -> int:
        return self._lives

    def press(self, color: int) -> str:
        """Return 'ok', 'round' (sequence completed, now longer), 'wrong', 'retry' or 'win'."""
        if not self.playing:
            raise RuntimeError("Game is over")
        if not 0 <= color < COLORS:
            raise ValueError("Unknown colour")
        if color != self._sequence[self._pos]:
            self._lives -= 1
            self._pos = 0
            if self._lives <= 0:
                self._lose()
                return "wrong"
            return "retry"
        self._pos += 1
        if self._pos < len(self._sequence):
            return "ok"
        self._score += 10
        if len(self._sequence) >= TARGET_LENGTH:
            self._win()
            return "win"
        self._sequence.append(self._rng.randrange(COLORS))
        self._pos = 0
        return "round"

    def hud(self) -> dict[str, object]:
        return {"hud.length": f"{len(self._sequence)}/{TARGET_LENGTH}", "hud.lives": self._lives}
