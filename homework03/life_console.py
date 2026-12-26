import curses

from life import GameOfLife
from ui import UI


class Console(UI):
    def draw_borders(self, screen) -> None:
        screen.box()

    def draw_grid(self, screen) -> None:
        height, width = screen.getmaxyx()
        for i, row in enumerate(self.life.curr_generation[: max(0, height - 2)]):
            if width > 2:
                screen.addstr(i + 1, 1, "".join("#" if cell else " " for cell in row[: width - 2]))

    def _play(self, screen) -> None:
        screen.timeout(120)
        while True:
            screen.erase()
            self.draw_borders(screen)
            self.draw_grid(screen)
            screen.refresh()
            if screen.getch() in (ord("q"), ord("Q"), 27):
                break
            if self.life.is_max_generations_exceeded or not self.life.is_changing:
                break
            self.life.step()

    def run(self) -> None:
        curses.wrapper(self._play)


if __name__ == "__main__":
    Console(GameOfLife((20, 60), max_generations=200)).run()
