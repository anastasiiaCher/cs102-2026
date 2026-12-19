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
        height, width = screen.getmaxyx()

        for i in range(self.life.rows):
            for j in range(self.life.cols):
                if i < height - 2 and j < width - 2:
                    if self.life.curr_generation[i][j] == 1:
                        screen.addch(i + 1, j + 1, "#")
                    else:
                        screen.addch(i + 1, j + 1, " ")

    def run(self) -> None:
        screen = curses.initscr()

        try:
            curses.noecho()
            curses.cbreak()
            screen.timeout(100)

            while True:
                screen.clear()

                self.draw_borders(screen)
                self.draw_grid(screen)

                screen.refresh()

                if screen.getch() == ord("q"):
                    break

                if self.life.is_max_generations_exceeded:
                    break

                if not self.life.is_changing:
                    break

                self.life.step()

        finally:
            curses.endwin()
