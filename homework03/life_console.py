import curses

from life import GameOfLife
from ui import UI


class Console(UI):
    def draw_borders(self, screen: curses.window) -> None:
        """Отобразить рамку."""
        screen.border()

    def draw_grid(self, screen: curses.window) -> None:
        """Отобразить состояние клеток."""
        height, width = screen.getmaxyx()
        for row, cells in enumerate(self.life.curr_generation[: height - 2]):
            line = "".join("#" if cell else " " for cell in cells[: width - 2])
            screen.addstr(row + 1, 1, line)

    def run(self) -> None:
        curses.wrapper(self._run)

    def _run(self, screen: curses.window) -> None:
        screen.timeout(100)
        while True:
            screen.erase()
            self.draw_borders(screen)
            self.draw_grid(screen)
            screen.refresh()

            if screen.getch() == ord("q"):
                return
            if not self.life.is_changing or self.life.is_max_generations_exceeded:
                return
            self.life.step()


if __name__ == "__main__":
    Console(GameOfLife((20, 60), max_generations=50)).run()
