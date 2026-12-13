import curses

from life import GameOfLife
from ui import UI


class Console(UI):
    def draw_borders(self, screen: curses.window) -> None:
        screen.border()
        _, width = screen.getmaxyx()
        title = f" Поколение {self.life.generations} | Q — выход "
        screen.addnstr(0, 1, title, width - 2)

    def draw_grid(self, screen: curses.window) -> None:
        height, width = screen.getmaxyx()
        for row, line in enumerate(self.life.curr_generation[: height - 2]):
            cells = "".join("#" if alive else " " for alive in line[: width - 2])
            screen.addstr(row + 1, 1, cells)

    def _play(self, screen: curses.window) -> None:
        screen.timeout(100)
        while True:
            screen.erase()
            height, width = screen.getmaxyx()
            if height >= 3 and width >= 3:
                self.draw_borders(screen)
                self.draw_grid(screen)
            screen.refresh()
            if screen.getch() in (ord("q"), ord("Q"), 27):
                return
            if self.life.is_max_generations_exceeded or not self.life.is_changing:
                return
            self.life.step()

    def run(self) -> None:
        curses.wrapper(self._play)


if __name__ == "__main__":
    Console(GameOfLife((20, 60))).run()
