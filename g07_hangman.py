"""Level 7 - Hangman (three tricky words, shared lives)."""

from ..core.base_game import BaseGame
from ..core.registry import register
from ..lib.validators import valid_letter
from .words import word_list

WORDS_TO_SOLVE = 3
LIVES = 7


@register(7)
class Hangman(BaseGame):
    rules_params = {"words": WORDS_TO_SOLVE, "lives": LIVES}

    def setup(self) -> None:
        self._words = self._rng.sample(word_list("hangman"), WORDS_TO_SOLVE)
        self._index = 0
        self._lives = LIVES
        self._solved = 0
        self._guessed: set[str] = set()

    @property
    def word(self) -> str:
        return self._words[self._index]

    @property
    def lives(self) -> int:
        return self._lives

    @property
    def guessed(self) -> set[str]:
        return set(self._guessed)

    @property
    def masked(self) -> str:
        return " ".join(c if c in self._guessed else "_" for c in self.word)

    def guess(self, letter: str) -> bool | None:
        """True = correct, False = wrong, None = repeated / ignored."""
        if not self.playing:
            raise RuntimeError("Game is over")
        letter = letter.lower()
        if not valid_letter(letter) or letter in self._guessed:
            return None
        self._guessed.add(letter)
        if letter in self.word:
            self._score += 5
            if all(c in self._guessed for c in self.word):
                self._solved += 1
                self._index += 1
                self._guessed.clear()
                if self._index >= WORDS_TO_SOLVE:
                    self._index = WORDS_TO_SOLVE - 1  # keep ``word`` valid
                    self._guessed = set(self.word)
                    self._win()
            return True
        self._lives -= 1
        if self._lives <= 0:
            self._lose()
        return False

    def hud(self) -> dict[str, object]:
        return {"hud.words": f"{self._solved}/{WORDS_TO_SOLVE}", "hud.lives": self._lives}
