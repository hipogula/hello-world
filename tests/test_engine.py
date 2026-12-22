import unittest
from hello_world import engine


class GuessTests(unittest.TestCase):
    def test_batch_stops_at_first_hit(B):
        A = "ABCD"
        C = iter(A)
        B.assertEqual(engine.guess_batch("C", A, 10, lambda _: next(C)), (3, True))

    def test_batch_gives_up_at_size(A):
        A.assertEqual(engine.guess_batch("Z", "AZ", 5, lambda _: "A"), (5, False))


class CoreTests(unittest.TestCase):
    def test_at_least_one_and_no_more_than_logical(A):
        import os

        A.assertTrue(1 <= engine.physical_cores() <= (os.cpu_count() or 1))


class SearchTests(unittest.TestCase):
    def test_monkeys_eventually_deliver(A):
        C = []
        B = engine.search(workers=2, delay=0, on_progress=lambda n, _: C.append(n))
        A.assertEqual(B.text, "HELLO, WORLD!")
        A.assertGreaterEqual(B.attempts, len(B.text))
        A.assertGreater(B.peak_bytes, 0)
        A.assertEqual(B.workers, 2)
        A.assertEqual(C, sorted(C))
        A.assertEqual(C[-1], len(B.text))

    def test_impossible_target_is_rejected(A):
        with A.assertRaises(ValueError):
            engine.search(target="hello")

    def test_zero_workers_is_rejected(A):
        with A.assertRaises(ValueError):
            engine.search(workers=0)


if __name__ == "__main__":
    unittest.main()
