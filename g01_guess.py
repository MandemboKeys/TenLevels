"""Level 1 - Guess the Number."""

from ..core.base_game import BaseGame
from ..core.registry import register

MAX_NUMBER = 50
TRIES = 8


@register(1)
class GuessNumber(BaseGame):
    rules_params = {"max": MAX_NUMBER, "tries": TRIES}

    def setup(self) -> None:
        self._target = self._rng.randint(1, MAX_NUMBER)
        self._tries_left = TRIES
        self.history: list[tuple[int, str]] = []

    @property
    def tries_left(self) -> int:
        return self._tries_left

    def guess(self, number: int) -> str:
        """Return 'low', 'high' or 'correct'. Raises ValueError for out-of-range input."""
        if not self.playing:
            raise RuntimeError("Game is over")
        if not 1 <= number <= MAX_NUMBER:
            raise ValueError("Number out of range")
        self._tries_left -= 1
        if number == self._target:
            result = "correct"
            self._score += 10 * self._tries_left
            self._win()
        else:
            result = "low" if number < self._target else "high"
            if self._tries_left == 0:
                self._lose()
        self.history.append((number, result))
        return result

    def hud(self) -> dict[str, object]:
        return {"hud.tries": self._tries_left}
