import curses
import time

from life import GameOfLife
from ui import UI


class Console(UI):
    def __init__(self, life: GameOfLife) -> None:
        super().__init__(life)

    def draw_borders(self, screen) -> None:
        """Отобразить рамку."""
        rows = self.life.rows
        cols = self.life.cols
        screen.addstr(0, 0, "+" + "-" * cols + "+")
        for row in range(1, rows + 1):
            screen.addstr(row, 0, "|")
            screen.addstr(row, cols + 1, "|")
        screen.addstr(rows + 1, 0, "+" + "-" * cols + "+")

    def draw_grid(self, screen) -> None:
        """Отобразить состояние клеток."""
        for row in range(self.life.rows):
            for col in range(self.life.cols):
                ch = "*" if self.life.curr_generation[row][col] == 1 else " "
                screen.addstr(row + 1, col + 1, ch)

    def run(self) -> None:
        screen = curses.initscr()
        curses.curs_set(0)
        screen.nodelay(True)

        try:
            while self.life.is_changing and not self.life.is_max_generations_exceeded:
                key = screen.getch()
                if key in (ord("q"), ord("Q"), 27):
                    break

                screen.clear()
                self.draw_borders(screen)
                self.draw_grid(screen)
                screen.refresh()

                self.life.step()
                time.sleep(0.2)

            if self.life.is_changing or self.life.is_max_generations_exceeded:
                screen.clear()
                self.draw_borders(screen)
                self.draw_grid(screen)
                screen.addstr(
                    self.life.rows + 2,
                    0,
                    f"Generation: {self.life.generations}. Press 'q' or any key to exit...",
                )
                screen.nodelay(False)
                screen.getch()
        finally:
            curses.endwin()
