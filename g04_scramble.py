"""Level 4 - Word Scramble."""

import random

from ..core.base_game import BaseGame
from ..core.registry import register
from .words import word_list

ROUNDS = 6
NEED = 5
MAX_MISTAKES = 3
TIME = 90.0


def scramble(word: str, rng) -> str:
    """Shuffle letters; guarantee the result differs from the word when possible."""
    letters = list(word)
    for _ in range(20):
        rng.shuffle(letters)
        if "".join(letters) != word:
            break
    return "".join(letters)


@register(4)
class WordScramble(BaseGame):
    time_limit = TIME
    rules_params = {"need": NEED, "rounds": ROUNDS, "mistakes": MAX_MISTAKES, "time": int(TIME)}

    def setup(self) -> None:
        self._words = self._rng.sample(word_list("scramble"), ROUNDS)
        self._index = 0
        self._solved = 0
        self._mistakes = 0

    @property
    def current_word(self) -> str:
        return self._words[self._index]

    @property
    def scrambled(self) -> str:
        # deterministic per word so redrawing the screen does not reshuffle
        return scramble(self.current_word, random.Random(self.current_word + str(self._index)))

    def answer(self, text: str) -> bool:
        if not self.playing:
            raise RuntimeError("Game is over")
        ok = text.strip().lower() == self.current_word
        if ok:
            self._solved += 1
            self._score += 20
            self._index += 1
            if self._solved >= NEED:
                self._win()
            elif self._index >= ROUNDS:
                self._lose()
        else:
            self._mistakes += 1
            if self._mistakes > MAX_MISTAKES:
                self._lose()
        return ok

    def hud(self) -> dict[str, object]:
        return {"hud.solved": f"{self._solved}/{NEED}", "hud.mistakes": f"{self._mistakes}/{MAX_MISTAKES}"}
