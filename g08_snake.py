"""Level 8 - Snake with obstacles."""

from ..core.base_game import BaseGame
from ..core.registry import register

COLS, ROWS = 24, 16
NEED = 12
STEPS_PER_SECOND = 8.0
OBSTACLES = 8
TIME = 120.0

DIRS = {"up": (0, -1), "down": (0, 1), "left": (-1, 0), "right": (1, 0)}


@register(8)
class Snake(BaseGame):
    time_limit = TIME
    rules_params = {"need": NEED, "time": int(TIME)}

    def setup(self) -> None:
        cx, cy = COLS // 2, ROWS // 2
        self._body = [(cx, cy), (cx - 1, cy), (cx - 2, cy)]  # head first
        self._dir = "right"
        self._queued: list[str] = []
        self._eaten = 0
        self._acc = 0.0
        self.obstacles: set[tuple[int, int]] = set()
        while len(self.obstacles) < OBSTACLES:
            cell = (self._rng.randrange(COLS), self._rng.randrange(ROWS))
            if abs(cell[1] - cy) > 1 and cell not in self.obstacles:  # keep start row clear
                self.obstacles.add(cell)
        self.food = self._place_food()

    @property
    def body(self) -> list[tuple[int, int]]:
        return list(self._body)

    @property
    def eaten(self) -> int:
        return self._eaten

    def _place_food(self) -> tuple[int, int]:
        free = [
            (x, y)
            for x in range(COLS)
            for y in range(ROWS)
            if (x, y) not in self._body and (x, y) not in self.obstacles
        ]
        return self._rng.choice(free)

    def turn(self, direction: str) -> None:
        """Queue a turn; 180-degree reversals are ignored."""
        if direction not in DIRS:
            raise ValueError(direction)
        last = self._queued[-1] if self._queued else self._dir
        dx, dy = DIRS[direction]
        ldx, ldy = DIRS[last]
        if (dx, dy) != (-ldx, -ldy) and len(self._queued) < 2:
            self._queued.append(direction)

    def tick(self, dt: float) -> None:
        super().tick(dt)
        if not self.playing:
            return
        self._acc += dt
        interval = 1.0 / STEPS_PER_SECOND
        while self._acc >= interval and self.playing:
            self._acc -= interval
            self.step()

    def step(self) -> None:
        if not self.playing:
            return
        if self._queued:
            self._dir = self._queued.pop(0)
        dx, dy = DIRS[self._dir]
        hx, hy = self._body[0]
        head = (hx + dx, hy + dy)
        will_eat = head == self.food
        tail_stays = self._body if will_eat else self._body[:-1]
        if not (0 <= head[0] < COLS and 0 <= head[1] < ROWS) or head in self.obstacles or head in tail_stays:
            self._lose()
            return
        self._body.insert(0, head)
        if will_eat:
            self._eaten += 1
            self._score += 5
            if self._eaten >= NEED:
                self._win()
                return
            self.food = self._place_food()
        else:
            self._body.pop()

    def hud(self) -> dict[str, object]:
        return {"hud.food": f"{self._eaten}/{NEED}"}
