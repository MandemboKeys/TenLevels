# TenLevels

A desktop game made of **ten different mini-games**. Pass level 1 to unlock level 2, and so on up to
level 10. Every level is a different game and each one is harder than the one before.

## Run

```bash
pip install -r requirements.txt
python -m tenlevels
```

Progress (JSON), run history (binary) and the log file are stored in `~/.tenlevels/`
(override with the `TENLEVELS_HOME` environment variable). The player name is entered on the menu.

**Rules of a run:** every time you open the game you start from level 1, and failing any level sends you back to
level 1 (best scores are kept). To change this, edit `FRESH_RUN_EACH_LAUNCH` and `RESTART_RUN_ON_FAIL` at the top of
`tenlevels/core/progress.py`.

## The ten levels

| # | Game | How you pass | Why it is harder than the previous level |
|---|------|--------------|-------------------------------------------|
| 1 | Guess the Number | Find a number 1-50 in 8 tries | Pure logic, no time pressure |
| 2 | Quick Math | 8 of 10 sums right in 60 s | Adds a clock and a mistake limit |
| 3 | Memory Match | All 8 pairs in 22 moves | Needs memory, move limit |
| 4 | Word Scramble | 5 of 6 words in 90 s, max 3 mistakes | Vocabulary under time pressure |
| 5 | Simon Says | Repeat a sequence up to length 8 (2 lives) | Growing short-term memory load |
| 6 | Target Practice | 20 hits in 40 s, max 5 misses | Real-time aiming; targets vanish in 1.3 s |
| 7 | Hangman | 3 rare words, 7 shared lives | Hard vocabulary, no clock but few lives |
| 8 | Snake | 12 apples in 120 s around rocks | Reflexes + planning, one mistake is fatal |
| 9 | Sliding Puzzle | Solve the 8-puzzle in 90 moves / 240 s | Needs a real strategy |
| 10 | Minesweeper | Clear 12x12 with 20 mines in 420 s | Deduction with permanent consequences |

## Tests

```bash
pip install pytest
python -m pytest -q          # 83 tests, headless
```

## Docker and installation package

```bash
docker build -t tenlevels . && docker run --rm tenlevels     # runs the tests
pip install build && python -m build                          # wheel + sdist in dist/
pip install dist/tenlevels-1.0.0-py3-none-any.whl && tenlevels
```

## Where the course-project requirements are covered

See [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) for the mapping of each topic of the
assignment (OOP, patterns, logging, serialization, localization, regex, resources, user library,
unit tests, deployment) to the code, plus a class diagram.
