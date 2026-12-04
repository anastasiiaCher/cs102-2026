import argparse
import curses

from life import GameOfLife
from ui import UI


class Console(UI):
    def draw_borders(self, screen) -> None:
        """Отобразить рамку."""
        height, width = screen.getmaxyx()
        rows = min(self.life.rows, height - 3)
        cols = min(self.life.cols, width - 2)
        if rows < 1 or cols < 1:
            return
        screen.addstr(0, 0, "+" + "-" * cols + "+")
        for row in range(1, rows + 1):
            screen.addch(row, 0, "|")
            screen.addch(row, cols + 1, "|")
        screen.addstr(rows + 1, 0, "+" + "-" * cols + "+")

    def draw_grid(self, screen) -> None:
        """Отобразить состояние клеток."""
        height, width = screen.getmaxyx()
        rows = min(self.life.rows, height - 3)
        cols = min(self.life.cols, width - 2)
        if rows < 1 or cols < 1:
            return
        for row in range(rows):
            line = "".join("#" if cell else " " for cell in self.life.curr_generation[row][:cols])
            screen.addstr(row + 1, 1, line)

    def _run(self, screen) -> None:
        screen.timeout(150)
        try:
            curses.curs_set(0)
        except curses.error:
            pass
        while True:
            screen.erase()
            self.draw_borders(screen)
            self.draw_grid(screen)
            height, width = screen.getmaxyx()
            if height >= 3 and width >= 2:
                screen.addnstr(height - 1, 0, f"Generation {self.life.generations} | Q: quit", width - 1)
            screen.refresh()
            if screen.getch() in (ord("q"), ord("Q"), 27):
                break
            if self.life.is_max_generations_exceeded or not self.life.is_changing:
                break
            self.life.step()

    def run(self) -> None:
        curses.wrapper(self._run)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("file", nargs="?", help="Initial grid file")
    parser.add_argument("--max-generations", type=int, default=50)
    args = parser.parse_args()
    life = GameOfLife.from_file(args.file) if args.file else GameOfLife((20, 60))
    life.max_generations = args.max_generations
    Console(life).run()
