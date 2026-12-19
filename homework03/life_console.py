import curses

from life import GameOfLife
from ui import UI


class Console(UI):
    def __init__(self, life: GameOfLife) -> None:
        super().__init__(life)

    def draw_borders(self, screen) -> None:
        """ Отобразить рамку. """
        screen.border()

    def draw_grid(self, screen) -> None:
        """ Отобразить состояние клеток. """
        height, width = screen.getmaxyx()
        for row, cells in enumerate(self.life.curr_generation[:height - 2]):
            line = "".join("#" if cell else " " for cell in cells[:width - 2])
            if line:
                screen.addstr(row + 1, 1, line)

    def run(self) -> None:
        curses.wrapper(self._run)

    def _run(self, screen) -> None:
        screen.timeout(100)
        while True:
            screen.erase()
            self.draw_borders(screen)
            self.draw_grid(screen)
            screen.refresh()
            if screen.getch() in (ord("q"), ord("Q")):
                return
            if self.life.is_max_generations_exceeded or not self.life.is_changing:
                return
            self.life.step()


if __name__ == "__main__":
    Console(GameOfLife((20, 40), max_generations=50)).run()
