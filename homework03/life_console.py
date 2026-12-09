"""Консольный интерфейс игры «Жизнь»."""

import curses

from life import GameOfLife
from ui import UI


class Console(UI):
    def __init__(self, life: GameOfLife) -> None:
        super().__init__(life)

    def draw_borders(self, screen) -> None:
        """Отобразить рамку."""
        screen.border()

    def draw_grid(self, screen) -> None:
        """Отобразить состояние клеток."""
        height, width = screen.getmaxyx()
        for row in range(min(self.life.rows, height - 2)):
            for col in range(min(self.life.cols, width - 2)):
                char = "#" if self.life.curr_generation[row][col] else " "
                screen.addstr(row + 1, col + 1, char)

    def run(self) -> None:
        screen = curses.initscr()
        curses.noecho()
        curses.cbreak()
        screen.timeout(100)

        while True:
            screen.erase()
            self.draw_borders(screen)
            self.draw_grid(screen)
            screen.refresh()

            key = screen.getch()
            if key in (ord("q"), ord("Q")):
                break

            if not self.life.is_changing or self.life.is_max_generations_exceeded:
                break

            self.life.step()

        curses.nocbreak()
        curses.echo()
        curses.endwin()
