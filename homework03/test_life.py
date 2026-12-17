import unittest

from life import GameOfLife


class TestGameOfLife(unittest.TestCase):
    def test_blinker(self) -> None:
        life = GameOfLife((3, 3), randomize=False)
        life.curr_generation = [[0, 0, 0], [1, 1, 1], [0, 0, 0]]
        life.step()
        self.assertEqual(life.curr_generation, [[0, 1, 0], [0, 1, 0], [0, 1, 0]])
        self.assertEqual(life.generations, 2)
        self.assertTrue(life.is_changing)
