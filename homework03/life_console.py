import curses

from life import GameOfLife
from ui import UI


class Console(UI):
    def __init__(self, life: GameOfLife) -> None:
        super().__init__(life)

    def draw_borders(self, screen) -> None:
        """ Отобразить рамку. """
        border = "+" + "-" * self.life.cols + "+"
        screen.addstr(0, 0, border)

        for i in range(self.life.rows):
            screen.addstr(i + 1, 0, "|")
            screen.addstr(i + 1, self.life.cols + 1, "|")
        screen.addstr(self.life.rows + 1, 0, border)

    def draw_grid(self, screen) -> None:
        """ Отобразить состояние клеток. """
        for i in range(self.life.rows):
            for j in range(self.life.cols):
                if self.life.curr_generation[i][j] == 1:
                    screen.addstr(i + 1, j + 1, "#")
                else:
                    screen.addstr(i + 1, j + 1, " ")

    def run(self) -> None:
        screen = curses.initscr()
        try:
            curses.noecho()
            curses.cbreak()
            screen.timeout(150)

            height, width = screen.getmaxyx()

            if height < self.life.rows + 3 or width < self.life.cols + 2:
                raise ValueError("Terminal is too small")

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
