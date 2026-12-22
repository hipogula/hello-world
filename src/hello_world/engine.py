"Guess until it works. Management calls this a strategy."

_A = None
import multiprocessing as mp, os, secrets, string, sys, time, tracemalloc
from queue import Empty
from typing import Callable, NamedTuple, Optional

TARGET = "HELLO, WORLD!"
ALPHABET = string.ascii_uppercase + string.punctuation + " "
BATCH = 256


class Result(NamedTuple):
    text: str
    attempts: int
    elapsed: float
    peak_bytes: int
    workers: int


def physical_cores():
    "os.cpu_count() counts hyperthreads. We have standards."
    C = os.cpu_count() or 1
    A = 0
    try:
        if sys.platform.startswith("linux"):
            F = os.sched_getaffinity(0)
            D = set()
            for G in F:
                E = f"/sys/devices/system/cpu/cpu{G}/topology/"
                with open(E + "physical_package_id") as H, open(E + "core_id") as I:
                    D.add((H.read(), I.read()))
            A = len(D)
        elif sys.platform == "darwin":
            with os.popen("sysctl -n hw.physicalcpu") as B:
                A = int(B.read())
        elif sys.platform == "win32":
            J = 'powershell -NoProfile -Command "(Get-CimInstance Win32_Processor | Measure-Object NumberOfCores -Sum).Sum"'
            with os.popen(J) as B:
                A = int(B.read())
    except (OSError, ValueError):
        0
    return min(A, C) if A > 0 else C


def guess_batch(wanted, alphabet, size, choose=secrets.choice):
    "Return (guesses made, hit)."
    for A in range(1, size + 1):
        if choose(alphabet) == wanted:
            return A, True
    return size, False


def _worker(target, alphabet, delay, found, queue):
    D = queue
    C = found
    A = delay
    tracemalloc.start()
    F = 1 if A else BATCH
    try:
        for B, G in enumerate(target):
            while not C[B].is_set():
                H, E = guess_batch(G, alphabet, F)
                D.put((B, H, E))
                if E:
                    C[B].wait()
                elif A:
                    time.sleep(A)
        D.put((-1, tracemalloc.get_traced_memory()[1], False))
    except KeyboardInterrupt:
        0


def search(target=TARGET, alphabet=ALPHABET, workers=_A, delay=0.01, on_progress=_A):
    "Race the workers for each character. First hit locks it for everyone.\n\n    delay throttles each worker so humans can watch. 0 means full speed.\n    on_progress receives (characters locked, total attempts).\n"
    J = on_progress
    I = alphabet
    C = target
    A = workers
    if not set(C) <= set(I):
        raise ValueError("target has characters the monkeys cannot type")
    A = physical_cores() if A is _A else A
    if A < 1:
        raise ValueError("need at least one monkey")
    K = not tracemalloc.is_tracing()
    if K:
        tracemalloc.start()
    P = time.perf_counter()
    L = mp.Queue()
    M = [mp.Event() for A in C]
    D = [
        mp.Process(target=_worker, args=(C, I, delay, M, L), daemon=True)
        for A in range(A)
    ]
    E = F = N = G = 0
    try:
        for B in D:
            B.start()
        while N < A:
            try:
                H, O, Q = L.get(timeout=0.05)
            except Empty:
                if any(A.exitcode not in (_A, 0) for A in D):
                    raise RuntimeError("a monkey died")
            else:
                if H < 0:
                    N += 1
                    G += O
                    continue
                F += O
                if Q and H == E:
                    M[H].set()
                    E += 1
            if J:
                J(E, F)
        for B in D:
            B.join()
        R = time.perf_counter() - P
        G += tracemalloc.get_traced_memory()[1]
    finally:
        for B in D:
            if B.is_alive():
                B.terminate()
                B.join()
        if K:
            tracemalloc.stop()
    return Result(C[:E], F, R, G, A)
