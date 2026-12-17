"""Level 2 - Quick Math."""

from ..core.base_game import BaseGame
from ..core.registry import register

QUESTIONS = 10
NEED = 8
MAX_WRONG = QUESTIONS - NEED
TIME = 60.0


@register(2)
class QuickMath(BaseGame):
    time_limit = TIME
    rules_params = {"questions": QUESTIONS, "need": NEED, "time": int(TIME)}

    def setup(self) -> None:
        self._asked = 0
        self._correct = 0
        self._wrong = 0
        self._question = ""
        self._answer = 0
        self._next_question()

    @property
    def question(self) -> str:
        return self._question

    @property
    def correct(self) -> int:
        return self._correct

    def _next_question(self) -> None:
        a, b = self._rng.randint(3, 30), self._rng.randint(3, 30)
        if self._rng.random() < 0.5:
            self._question, self._answer = f"{a} + {b}", a + b
        else:
            a, b = max(a, b), min(a, b)
            self._question, self._answer = f"{a} - {b}", a - b

    def answer(self, value: int) -> bool:
        if not self.playing:
            raise RuntimeError("Game is over")
        ok = value == self._answer
        self._asked += 1
        if ok:
            self._correct += 1
            self._score += 5
        else:
            self._wrong += 1
        if self._correct >= NEED:
            self._win()
        elif self._wrong > MAX_WRONG:
            self._lose()
        else:
            self._next_question()
        return ok

    def hud(self) -> dict[str, object]:
        return {"hud.correct": f"{self._correct}/{NEED}", "hud.wrong": f"{self._wrong}/{MAX_WRONG}"}
