import curses

from life import GameOfLife
from ui import UI


class Console(UI):
    def draw_borders(self, screen: curses.window) -> None:
        height, width = screen.getmaxyx()
        if height >= 2 and width >= 2:
            screen.border()

    def draw_grid(self, screen: curses.window) -> None:
        height, width = screen.getmaxyx()
        if height <= 2 or width <= 2:
            return

        for row_index, row in enumerate(self.life.curr_generation[: height - 2], start=1):
            line = "".join("#" if cell else " " for cell in row[: width - 2])
            if line:
                screen.addstr(row_index, 1, line)

    def run(self) -> None:
        curses.wrapper(self._run)

    def _run(self, screen: curses.window) -> None:
        screen.timeout(150)
        while True:
            screen.erase()
            self.draw_borders(screen)
            self.draw_grid(screen)
            screen.refresh()

            key = screen.getch()
            if key in (ord("q"), ord("Q"), 27):
                return
            if self.life.is_max_generations_exceeded or not self.life.is_changing:
                return
            self.life.step()


if __name__ == "__main__":
    Console(GameOfLife((22, 78), max_generations=50)).run()
