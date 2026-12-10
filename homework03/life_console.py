"""this module makes little scribbles in the console window"""

import curses

from life import GameOfLife
from ui import UI


class Console(UI):
    """this class is responsible for all the little scribbles"""

    def __init__(self, life: GameOfLife) -> None:
        super().__init__(life)

    def draw_borders(self, screen) -> None:
        """Отобразить рамку."""
        screen.addstr(0, 0, "+" + "-" * self.life.cols + "+")
        for row in range(1, self.life.rows + 1):
            screen.addstr(row, 0, "|")
            screen.addstr(row, self.life.cols + 1, "|")
        screen.addstr(self.life.rows + 1, 0, "+" + "-" * self.life.cols + "+")

    def draw_grid(self, screen) -> None:
        """Отобразить состояние клеток."""
        for row in range(self.life.rows):
            line = "".join(
                "*" if cell == 1 else " " for cell in self.life.curr_generation[row]
            )
            screen.addstr(row + 1, 1, line)

    def run(self) -> None:
        screen = curses.initscr()
        curses.curs_set(0)
        screen.timeout(100)
        try:
            while self.life.is_changing and not self.life.is_max_generations_exceeded:
                screen.clear()
                self.draw_borders(screen)
                self.draw_grid(screen)
                screen.refresh()
                if screen.getch() == ord("q"):
                    break
                self.life.step()
        finally:
            curses.endwin()
