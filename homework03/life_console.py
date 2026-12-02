"""Консольный интерфейс игры «Жизнь» на curses."""

import curses

from life import GameOfLife
from ui import UI


class Console(UI):
    """Консольная версия игры."""

    def __init__(self, life: GameOfLife) -> None:
        super().__init__(life)

    def draw_borders(self, screen) -> None:
        """Отобразить рамку."""
        screen.border()

    def draw_grid(self, screen) -> None:
        """Отобразить состояние клеток."""
        max_y, max_x = screen.getmaxyx()
        for i, row in enumerate(self.life.curr_generation):
            for j, cell in enumerate(row):
                if i + 1 < max_y - 1 and j + 1 < max_x - 1:
                    screen.addch(i + 1, j + 1, "*" if cell else " ")

    def run(self) -> None:
        screen = curses.initscr()
        curses.curs_set(0)
        screen.nodelay(True)
        try:
            running = True
            while running:
                screen.clear()
                self.draw_borders(screen)
                self.draw_grid(screen)
                screen.refresh()

                if screen.getch() == ord("q"):
                    break

                self.life.step()
                if self.life.is_max_generations_exceeded or not self.life.is_changing:
                    running = False
                curses.napms(100)
        finally:
            curses.endwin()


if __name__ == "__main__":
    life = GameOfLife((24, 80), max_generations=None)
    Console(life).run()
