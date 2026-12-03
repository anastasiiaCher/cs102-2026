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

        for col in range(cols + 2):
            self._safe_addch(screen, 0, col, "-")
            self._safe_addch(screen, rows + 1, col, "-")

        for row in range(1, rows + 1):
            self._safe_addch(screen, row, 0, "|")
            self._safe_addch(screen, row, cols + 1, "|")

        self._safe_addch(screen, 0, 0, "+")
        self._safe_addch(screen, 0, cols + 1, "+")
        self._safe_addch(screen, rows + 1, 0, "+")
        self._safe_addch(screen, rows + 1, cols + 1, "+")

    def draw_grid(self, screen) -> None:
        """Отобразить состояние клеток."""
        for row in range(self.life.rows):
            for col in range(self.life.cols):
                char = "*" if self.life.curr_generation[row][col] == 1 else " "
                self._safe_addch(screen, row + 1, col + 1, char)

    def run(self) -> None:
        screen = curses.initscr()
        try:
            curses.cbreak()
            curses.noecho()
            curses.curs_set(0)
            screen.keypad(True)
            screen.nodelay(True)

            while self.life.is_changing and not self.life.is_max_generations_exceeded:
                key = screen.getch()
                if key in (ord("q"), ord("Q"), 27):  # q, Q или Esc
                    break

                screen.erase()
                self.draw_borders(screen)
                self.draw_grid(screen)

                max_y, max_x = screen.getmaxyx()
                status = f" Gen: {self.life.generations} | 'q' - quit "
                if max_y > 1 and max_x > 2:
                    screen.addnstr(0, 2, status, max_x - 4)

                screen.refresh()
                time.sleep(0.2)
                self.life.step()
        finally:
            screen.nodelay(False)
            screen.keypad(False)
            curses.curs_set(1)
            curses.echo()
            curses.nocbreak()
            curses.endwin()

    def _safe_addch(self, screen, y: int, x: int, ch: str) -> None:
        max_y, max_x = screen.getmaxyx()
        if (
            0 <= y < max_y
            and 0 <= x < max_x
            and not (y == max_y - 1 and x == max_x - 1)
        ):
            screen.addch(y, x, ch)


if __name__ == "__main__":
    game = GameOfLife((10, 30), randomize=True, max_generations=50)
    console = Console(game)
    console.run()
