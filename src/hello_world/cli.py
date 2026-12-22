"Terminal theatre. The guesses are real and the suspense is optional."

import os, secrets, sys, time
from .engine import ALPHABET, TARGET, physical_cores, search

USAGE = "usage: stochastic-hello [--fast]"
GREEN, DIM, RESET, CLEAR = "\x1b[32m", "\x1b[2m", "\x1b[0m", "\x1b[K"


def frame(locked, attempts):
    A = locked
    B = "".join(secrets.choice(ALPHABET) for A in TARGET[A:])
    return f"\r{GREEN}{TARGET[:A]}{RESET}{DIM}{B}{RESET}  attempts: {attempts:,}{CLEAR}"


def main():
    B = sys.argv[1:]
    if B in (["-h"], ["--help"]):
        print(USAGE)
        return 0
    if B not in ([], ["--fast"]):
        print(USAGE, file=sys.stderr)
        return 2
    C = sys.stdout.isatty()
    if C and os.name == "nt":
        os.system("")
    D = 0.0

    def E(locked, attempts):
        nonlocal D
        A = time.monotonic()
        if C and A - D >= 1 / 30:
            D = A
            print(frame(locked, attempts), end="", flush=True)

    try:
        A = search(workers=physical_cores(), delay=0 if B else 0.01, on_progress=E)
    except KeyboardInterrupt:
        print("\naborted. Shakespeare can wait.", file=sys.stderr)
        return 130
    print(frame(len(A.text), A.attempts) if C else A.text)
    print(f"\ntime         {A.elapsed:.3f} s")
    print(f"guesses      {A.attempts:,}")
    print(f"guesses/s    {A.attempts/A.elapsed:,.0f}")
    print(f"peak memory  {A.peak_bytes/1024:,.1f} KiB (Python heap, peaks summed)")
    print(f"processes    {A.workers} (one per physical core)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
