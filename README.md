# Hello, World!

[![asciicast](https://asciinema.org)](https://asciinema.org/a/ZuSEoauSgxMFim29)

`print("HELLO, WORLD!")` works on the first try. Where is the sport in that?

This guesses the string one character at a time with a cryptographically
secure RNG, on every physical core, until it is right. It is the Infinite
Monkey Theorem with a much smaller monkey budget: locking characters
individually turns 59^13 attempts into roughly 59 * 13.

## Run

    python -m venv .venv
    source .venv/bin/activate        # Windows: .venv\Scripts\activate
    pip install .
    hello-world            # throttled, so you can watch
    hello-world --fast     # unthrottled, so you can't

## Test

    python -m unittest discover -s tests

## How it works

- One process per physical core. The GIL stays home.
- All workers race for the same position.
- A hit goes to the parent through a `Queue`. The parent sets that
  position's `Event`, and everyone moves on.
- Guesses come from `secrets.choice`. Nobody is attacking your greeting,
  but now they can't.

## Numbers, honestly

- Time includes process startup, which costs far more than the search.
- The default mode sleeps 10 ms between guesses. Guesses/s reflects that.
- Memory is what `tracemalloc` sees: Python allocations, not RSS. The
  per-process peaks are summed, so read it as an upper bound.
- More cores do not make this a better idea.

## FAQ

**Is this production ready?**
It prints a greeting. Eventually.

**Why?**
No.
