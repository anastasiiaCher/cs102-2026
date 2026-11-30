import curses

from life import GameOfLife
from ui import UI


class Console(UI):
    def __init__(self, life: GameOfLife) -> None:
        super().__init__(life)

    def draw_borders(self, screen) -> None:
        """Отобразить рамку."""
        screen.border()

    def draw_grid(self, screen) -> None:
        """Отобразить состояние клеток."""
        max_y, max_x = screen.getmaxyx()
        for i, row in enumerate(self.life.curr_generation):
            for j, cell in enumerate(row):
                if cell == 1 and i + 1 < max_y - 1 and j + 1 < max_x - 1:
                    screen.addstr(i + 1, j + 1, "*")

    def run(self) -> None:
        screen = curses.initscr()
        curses.curs_set(0)
        curses.noecho()
        screen.timeout(500)
        while True:
            screen.clear()
            self.draw_borders(screen)
            self.draw_grid(screen)
            screen.refresh()

            self.life.step()

            if screen.getch() == ord("q"):
                break
            if (
                self.life.is_max_generations_exceeded
                or not self.life.is_changing
            ):
                break
        curses.endwin()
