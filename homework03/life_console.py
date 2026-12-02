import curses
import time

from life import GameOfLife
from ui import UI


class Console(UI):
    def __init__(self, life: GameOfLife) -> None:
        super().__init__(life)

    def draw_borders(self, screen) -> None:
        """ Отобразить рамку. """
        screen.border(0)

    def draw_grid(self, screen) -> None:
        """ Отобразить состояние клеток. """
        for row in range(self.life.rows):
            for col in range(self.life.cols):
                ch = "*" if self.life.curr_generation[row][col] == 1 else " "
                screen.addch(row + 1, col + 1, ch)

    def run(self) -> None:
        screen = curses.initscr()
        curses.curs_set(0)
        win = curses.newwin(self.life.rows + 2, self.life.cols + 2, 0, 0)
        win.nodelay(True)

        try:
            while self.life.is_changing and not self.life.is_max_generations_exceeded:
                win.clear()
                self.draw_borders(win)
                self.draw_grid(win)
                win.refresh()

                key = win.getch()
                if key in (ord("q"), ord("Q")):
                    break

                self.life.step()
                time.sleep(0.1)
        finally:
            curses.endwin()


if __name__ == "__main__":
    life = GameOfLife((24, 80), max_generations=500)
    ui = Console(life)
    ui.run()