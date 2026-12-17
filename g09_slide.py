"""Level 9 - Sliding Puzzle (8-puzzle)."""

from ..core.base_game import BaseGame
from ..core.registry import register

SIZE = 3
SHUFFLE_MOVES = 45
MAX_MOVES = 90
TIME = 240.0
SOLVED = list(range(1, SIZE * SIZE)) + [0]  # 0 is the blank


@register(9)
class SlidingPuzzle(BaseGame):
    time_limit = TIME
    rules_params = {"moves": MAX_MOVES, "time": int(TIME)}

    def setup(self) -> None:
        self._tiles = list(SOLVED)
        self._moves = 0
        previous = -1
        # random walk from the solved state => always solvable
        while True:
            for _ in range(SHUFFLE_MOVES):
                options = [i for i in self._neighbours(self._blank()) if i != previous]
                choice = self._rng.choice(options)
                previous = self._blank()
                self._swap(choice)
            if self._tiles != SOLVED:
                break

    @property
    def tiles(self) -> list[int]:
        return list(self._tiles)

    @property
    def moves(self) -> int:
        return self._moves

    def _blank(self) -> int:
        return self._tiles.index(0)

    @staticmethod
    def _neighbours(index: int) -> list[int]:
        r, c = divmod(index, SIZE)
        out = []
        if r > 0:
            out.append(index - SIZE)
        if r < SIZE - 1:
            out.append(index + SIZE)
        if c > 0:
            out.append(index - 1)
        if c < SIZE - 1:
            out.append(index + 1)
        return out

    def _swap(self, index: int) -> None:
        b = self._blank()
        self._tiles[b], self._tiles[index] = self._tiles[index], self._tiles[b]

    def move(self, index: int) -> bool:
        """Slide the tile at ``index`` into the blank if they touch."""
        if not self.playing or index not in self._neighbours(self._blank()):
            return False
        self._swap(index)
        self._moves += 1
        if self._tiles == SOLVED:
            self._score += max(0, MAX_MOVES - self._moves)
            self._win()
        elif self._moves >= MAX_MOVES:
            self._lose()
        return True

    def hud(self) -> dict[str, object]:
        return {"hud.moves": f"{self._moves}/{MAX_MOVES}"}
