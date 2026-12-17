"""Level 6 - Target Practice (real-time aiming)."""

import math
from dataclasses import dataclass

from ..core.base_game import BaseGame
from ..core.registry import register

FIELD_W, FIELD_H = 880, 440
RADIUS = 26
LIFETIME = 1.3
NEED = 20
MAX_MISSES = 5
TIME = 40.0


@dataclass
class Target:
    x: float
    y: float
    age: float = 0.0


@register(6)
class TargetPractice(BaseGame):
    time_limit = TIME
    rules_params = {"need": NEED, "misses": MAX_MISSES, "time": int(TIME)}

    def setup(self) -> None:
        self._hits = 0
        self._misses = 0
        self.target = self._spawn()

    def _spawn(self) -> Target:
        return Target(
            self._rng.uniform(RADIUS, FIELD_W - RADIUS),
            self._rng.uniform(RADIUS, FIELD_H - RADIUS),
        )

    def _miss(self) -> None:
        self._misses += 1
        if self._misses > MAX_MISSES:
            self._lose()

    def tick(self, dt: float) -> None:
        super().tick(dt)
        if not self.playing:
            return
        self.target.age += dt
        if self.target.age >= LIFETIME:
            self._miss()
            self.target = self._spawn()

    def click(self, x: float, y: float) -> bool:
        """Click at field coordinates. True when the target is hit."""
        if not self.playing:
            return False
        if math.hypot(x - self.target.x, y - self.target.y) <= RADIUS:
            self._hits += 1
            self._score += 3
            if self._hits >= NEED:
                self._win()
            else:
                self.target = self._spawn()
            return True
        self._miss()
        return False

    def hud(self) -> dict[str, object]:
        return {"hud.hits": f"{self._hits}/{NEED}", "hud.misses": f"{self._misses}/{MAX_MISSES}"}
