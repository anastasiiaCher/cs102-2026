import curses

from life import GameOfLife
from ui import UI


class Console(UI):
    def __init__(self, life: GameOfLife) -> None:
        super().__init__(life)

    def draw_borders(self, screen) -> None:
        """Отобразить рамку."""
        screen.border(0)

    def draw_grid(self, screen) -> None:
        """Отобразить состояние клеток."""
        for row_idx, row in enumerate(self.life.curr_generation):
            for col_idx, cell in enumerate(row):
                if cell:
                    screen.addch(row_idx + 1, col_idx + 1, "*")

    def run(self) -> None:
        screen = curses.initscr()
        curses.noecho()
        curses.curs_set(0)
        screen.nodelay(True)
        try:
            while True:
                screen.erase()
                self.draw_borders(screen)
                self.draw_grid(screen)
                screen.refresh()

                if screen.getch() == ord("q"):
                    break
                if not self.life.is_changing or self.life.is_max_generations_exceeded:
                    break

                self.life.step()
                curses.napms(100)
        finally:
            curses.endwin()
