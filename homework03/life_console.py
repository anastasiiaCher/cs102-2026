import curses

from life import GameOfLife
from ui import UI


class Console(UI):
    def draw_borders(self, screen: curses.window) -> None:
        screen.border()

    def draw_grid(self, screen: curses.window) -> None:
        height, width = screen.getmaxyx()
        if height <= 2 or width <= 2:
            return
        for row_index, row in enumerate(self.life.curr_generation[: height - 2], start=1):
            line = "".join("#" if cell else " " for cell in row[: width - 2])
            screen.addstr(row_index, 1, line)

    def run(self) -> None:
        curses.wrapper(self._run)

    def _run(self, screen: curses.window) -> None:
        screen.timeout(100)
        while True:
            screen.erase()
            self.draw_borders(screen)
            self.draw_grid(screen)
            screen.refresh()
            if screen.getch() in (ord("q"), ord("Q")):
                break
            if self.life.is_max_generations_exceeded or not self.life.is_changing:
                break
            self.life.step()


if __name__ == "__main__":
    Console(GameOfLife((20, 60), max_generations=50)).run()
