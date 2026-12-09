import curses

from life import GameOfLife
from ui import UI


class Console(UI):
    def draw_borders(self, screen) -> None:
        screen.border()

    def draw_grid(self, screen) -> None:
        height, width = screen.getmaxyx()
        for row, cells in enumerate(self.life.curr_generation[: max(0, height - 2)], start=1):
            line = "".join("#" if alive else " " for alive in cells[: max(0, width - 2)])
            if line:
                screen.addstr(row, 1, line)

    def run(self) -> None:
        curses.wrapper(self._play)

    def _play(self, screen) -> None:
        screen.timeout(100)
        while True:
            screen.erase()
            self.draw_borders(screen)
            self.draw_grid(screen)
            screen.refresh()
            if screen.getch() in (ord("q"), ord("Q"), 27):
                return
            if self.life.is_max_generations_exceeded or not self.life.is_changing:
                return
            self.life.step()


if __name__ == "__main__":
    Console(GameOfLife((24, 80))).run()
