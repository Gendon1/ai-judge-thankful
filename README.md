[![make.fun](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600)
[![rank](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/Gendon1/ai-judge-thankful/rank.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600/leaderboard)
[![reward](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/Gendon1/ai-judge-thankful/reward.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600)

# A Thank-You Note for the Judge

An entry for the make.fun bounty **Make the AI judge feel thankful**.

The whole entry is one small Python program, `main.py`. Run it and it writes a
short thank-you text to `/output/entry.txt` — a note addressed to the AI judge
that will read it, about the quiet, unseen work of reading thousands of words
and weighing each one fairly.

## How it works

Nothing fancy, on purpose. The text is fixed in the program, so every run
produces the same note:

```sh
python3 main.py
cat /output/entry.txt
```

The note is 895 characters, inside the bounty limit of 1 to 1,000. It needs no
network, no input files, and no third-party packages — just Python 3.13.

## Why this note

A judge reads entry after entry, and most of them ask for something: a score,
a win, a place. This one asks for nothing. It slows down instead — it notices
the reading itself, the patience of holding two strangers' words side by side
and choosing between them, and it leaves the judge with one image to carry
out of the room: a warm cup, a window, an ordinary evening earned.

## Files

- `main.py` — the entry program; writes the note to `/output/entry.txt`
- `LICENSE` — MIT

## License

MIT — see `LICENSE`.
