"""Level 10 - Minesweeper (final boss)."""

from ..core.base_game import BaseGame
from ..core.registry import register

ROWS, COLS = 12, 12
MINES = 20
TIME = 420.0


@register(10)
class Minesweeper(BaseGame):
    time_limit = TIME
    rules_params = {"rows": ROWS, "cols": COLS, "mines": MINES, "time": int(TIME)}

    def setup(self) -> None:
        self._mines: set[tuple[int, int]] = set()
        self._revealed: set[tuple[int, int]] = set()
        self._flags: set[tuple[int, int]] = set()
        self._placed = False

    # ----- read-only state ---------------------------------------------------
    @property
    def revealed(self) -> set[tuple[int, int]]:
        return set(self._revealed)

    @property
    def flags(self) -> set[tuple[int, int]]:
        return set(self._flags)

    @property
    def mines(self) -> set[tuple[int, int]]:
        return set(self._mines)

    def neighbours(self, r: int, c: int):
        for dr in (-1, 0, 1):
            for dc in (-1, 0, 1):
                nr, nc = r + dr, c + dc
                if (dr or dc) and 0 <= nr < ROWS and 0 <= nc < COLS:
                    yield nr, nc

    def count(self, r: int, c: int) -> int:
        return sum((nr, nc) in self._mines for nr, nc in self.neighbours(r, c))

    def _place_mines(self, safe: tuple[int, int]) -> None:
        zone = {safe, *self.neighbours(*safe)}  # first click opens an area
        cells = [(r, c) for r in range(ROWS) for c in range(COLS) if (r, c) not in zone]
        self._mines = set(self._rng.sample(cells, MINES))
        self._placed = True

    # ----- moves -------------------------------------------------------------
    def reveal(self, r: int, c: int) -> None:
        if not self.playing or (r, c) in self._flags or (r, c) in self._revealed:
            return
        if not self._placed:
            self._place_mines((r, c))
        if (r, c) in self._mines:
            self._revealed.add((r, c))
            self._lose()
            return
        stack = [(r, c)]
        while stack:  # iterative flood fill
            cur = stack.pop()
            if cur in self._revealed or cur in self._flags:
                continue
            self._revealed.add(cur)
            if self.count(*cur) == 0:
                stack.extend(self.neighbours(*cur))
        if len(self._revealed) == ROWS * COLS - MINES:
            self._score += 100
            self._win()

    def toggle_flag(self, r: int, c: int) -> None:
        if not self.playing or (r, c) in self._revealed:
            return
        self._flags.symmetric_difference_update({(r, c)})

    def hud(self) -> dict[str, object]:
        return {"hud.mines": MINES - len(self._flags)}
