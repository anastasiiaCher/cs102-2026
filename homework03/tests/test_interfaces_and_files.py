import importlib
import pathlib
import tempfile
import unittest
from unittest.mock import MagicMock, patch

import pygame
from life import GameOfLife
from life_console import Console
from life_gui import GUI


class FilesAndRulesTest(unittest.TestCase):
    def test_glider_moves_and_roundtrips(self):
        game = GameOfLife.from_file(pathlib.Path(__file__).parents[1] / "glider.txt")
        for _ in range(4):
            game.step()
        self.assertEqual(
            game.curr_generation,
            [
                [0, 0, 0, 0, 0],
                [0, 0, 1, 0, 0],
                [0, 0, 0, 1, 0],
                [0, 1, 1, 1, 0],
                [0, 0, 0, 0, 0],
            ],
        )
        with tempfile.TemporaryDirectory() as directory:
            filename = pathlib.Path(directory) / "saved.txt"
            game.save(filename)
            self.assertEqual(GameOfLife.from_file(filename).curr_generation, game.curr_generation)

    def test_simultaneous_update_and_independent_previous(self):
        game = GameOfLife((5, 5), randomize=False, max_generations=None)
        game.curr_generation[2][1:4] = [1, 1, 1]
        original = [row[:] for row in game.curr_generation]
        next_generation = game.get_next_generation()
        self.assertEqual(game.curr_generation, original)
        self.assertEqual([row[2] for row in next_generation], [0, 1, 1, 1, 0])
        game.step()
        game.curr_generation[0][0] = 1
        self.assertEqual(game.prev_generation, original)
        self.assertFalse(game.is_max_generations_exceeded)

    def test_still_life_and_limit(self):
        game = GameOfLife((4, 4), randomize=False, max_generations=2)
        game.curr_generation[1][1:3] = [1, 1]
        game.curr_generation[2][1:3] = [1, 1]
        game.step()
        self.assertFalse(game.is_changing)
        self.assertTrue(game.is_max_generations_exceeded)

    def test_invalid_files(self):
        with tempfile.TemporaryDirectory() as directory:
            filename = pathlib.Path(directory) / "bad.txt"
            for contents in ("", "00\n0\n", "02\n00\n"):
                filename.write_text(contents)
                with self.assertRaises(ValueError):
                    GameOfLife.from_file(filename)


class InterfaceTest(unittest.TestCase):
    def setUp(self):
        # The teacher's prototype tests mock the shared pygame display.
        pygame.display = importlib.import_module("pygame.display")
        pygame.init()

    def tearDown(self):
        pygame.quit()

    def test_gui_pause_edit_resume_and_quit(self):
        game = GameOfLife((4, 6), randomize=False)
        gui = GUI(game, cell_size=20)
        space = pygame.event.Event(pygame.KEYDOWN, key=pygame.K_SPACE)
        click = pygame.event.Event(pygame.MOUSEBUTTONDOWN, button=1, pos=(45, 25))
        gui.handle_event(click)
        self.assertEqual(game.curr_generation[1][2], 0)
        gui.handle_event(space)
        self.assertTrue(gui.paused)
        gui.handle_event(click)
        self.assertEqual(game.curr_generation[1][2], 1)
        gui.draw_grid()
        self.assertEqual(tuple(gui.screen.get_at((45, 25)))[:3], (0, 255, 0))
        gui.handle_event(click)
        self.assertEqual(game.curr_generation[1][2], 0)
        gui.handle_event(space)
        self.assertFalse(gui.paused)
        self.assertFalse(gui.handle_event(pygame.event.Event(pygame.QUIT)))

    def test_gui_run_stops_advancing_at_limit(self):
        game = GameOfLife((4, 4), randomize=False, max_generations=1)
        gui = GUI(game)
        with patch("pygame.event.get", side_effect=[[], [pygame.event.Event(pygame.QUIT)]]):
            gui.run()
        self.assertEqual(game.generations, 1)
        self.assertTrue(gui.paused)

    def test_console_quit_without_stepping(self):
        game = GameOfLife((2, 2), randomize=False)
        screen = MagicMock()
        screen.getmaxyx.return_value = (5, 12)
        screen.getch.return_value = ord("q")
        with patch("life_console.curses.curs_set"):
            Console(game)._run(screen)
        self.assertEqual(game.generations, 1)
        self.assertEqual(screen.addch.call_count, 4)

    def test_console_stops_at_limit(self):
        game = GameOfLife((5, 5), randomize=False, max_generations=2)
        game.curr_generation[2][1:4] = [1, 1, 1]
        screen = MagicMock()
        screen.getmaxyx.return_value = (10, 20)
        screen.getch.return_value = -1
        with patch("life_console.curses.curs_set"):
            Console(game)._run(screen)
        self.assertEqual(game.generations, 2)
