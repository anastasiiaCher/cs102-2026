import curses

from life import GameOfLife
from ui import UI


class Console(UI):
    def __init__(self, life: GameOfLife) -> None:
        super().__init__(life)

    def draw_borders(self, screen) -> None:
        """ Отобразить рамку. """
        rows = self.life.rows
        cols = self.life.cols
        for row in range(rows + 2):
            if row == 0 or row == rows + 1:
                screen.addstr(row, 0, "+" + "-" * cols + "+")
            elif row in range(1, rows + 1):
                screen.addstr(row, 0, "|")
                screen.addstr(row, cols + 1, "|")

    def draw_grid(self, screen) -> None:
        """ Отобразить состояние клеток. """
        for row in range(self.life.rows):
            line = "".join("O" if cell else "." for cell in self.life.curr_generation[row])
            screen.addstr(row + 1, 1, line)

    def run(self) -> None:
        screen = curses.initscr()
        curses.noecho()
        curses.cbreak()
        screen.keypad(True)
        screen.timeout(100)
        try:
            terminal_height, terminal_width = screen.getmaxyx()
            rows = min(self.life.rows, terminal_height - 3)
            cols = min(self.life.cols, terminal_width - 3)
            if rows < 1 or cols < 1:
                raise RuntimeError("Увеличьте размер терминала для запуска игры.")

            self.life.rows = rows
            self.life.cols = cols
            self.life.curr_generation = [
                row[:cols] for row in self.life.curr_generation[:rows]
            ]
            self.life.prev_generation = [
                row[:cols] for row in self.life.prev_generation[:rows]
            ]

            while True:
                screen.erase()
                self.draw_borders(screen)
                self.draw_grid(screen)
                screen.refresh()

                try:
                    key = screen.get_wch()
                except curses.error:
                    key = None
                if key in ("q", "Q", "й", "Й", "\x1b"):
                    break
                if (
                    self.life.is_changing
                    and not self.life.is_max_generations_exceeded
                ):
                    self.life.step()
        finally:
            curses.nocbreak()
            screen.keypad(False)
            curses.echo()
            curses.endwin()


if __name__ == "__main__":
    Console(GameOfLife((18, 60))).run()
