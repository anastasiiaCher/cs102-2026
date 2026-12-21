import curses

from life import GameOfLife
from ui import UI


class Console(UI):
    def draw_borders(self, screen: curses.window) -> None:
        screen.border()

    def draw_grid(self, screen: curses.window) -> None:
        height, width = screen.getmaxyx()
        for y, row in enumerate(self.life.curr_generation[: height - 3], 1):
            cells = "".join("#" if cell else "." for cell in row[: width - 2])
            screen.addstr(y, 1, cells)

    def _run(self, screen: curses.window) -> None:
        screen.timeout(100)
        while True:
            screen.erase()
            height, width = screen.getmaxyx()
            if height >= 4 and width >= 3:
                self.draw_borders(screen)
                self.draw_grid(screen)
                status = f"Generation: {self.life.generations} | Q: quit"
                screen.addnstr(height - 2, 1, status, width - 2)
            screen.refresh()

            if screen.getch() in (ord("q"), ord("Q"), 27):
                return
            if self.life.is_max_generations_exceeded or not self.life.is_changing:
                return
            self.life.step()

    def run(self) -> None:
        curses.wrapper(self._run)


if __name__ == "__main__":
    Console(GameOfLife((20, 40), max_generations=300)).run()
