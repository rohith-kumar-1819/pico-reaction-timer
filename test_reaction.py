import unittest
from reaction import ReactionTimer


class TimerTests(unittest.TestCase):
    def test_early_press(self):
        for dt in (999, 1000):
            game = ReactionTimer(1000)
            game.poll(dt, True)
            self.assertEqual(game.result, "False start")
            self.assertIsNone(game.cue)

    def test_measure_from_actual_cue(self):
        game = ReactionTimer(1000)
        game.poll(998, False)
        self.assertIsNone(game.cue)
        game.poll(5, False)
        game.poll(210, False)
        game.poll(7, True)
        game.poll(1, True)
        self.assertEqual(game.result, "217 ms")

    def test_timeout(self):
        game = ReactionTimer(1000)
        game.poll(1000, False)
        game.poll(4999, False)
        self.assertIsNone(game.result)
        game.poll(1, False)
        self.assertEqual(game.result, "Timeout")


if __name__ == "__main__":
    unittest.main()
