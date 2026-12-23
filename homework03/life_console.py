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
        for i, row in enumerate(self.life.curr_generation):
            for j, cell in enumerate(row):
                if i + 1 < height - 1 and j + 1 < width - 1:
                    symbol = "#" if cell == 1 else " "
                    screen.addch(i + 1, j + 1, symbol)

    def run(self) -> None:
        screen = curses.initscr()
        curses.noecho()
        curses.cbreak()
        screen.keypad(True)
        screen.timeout(200)

        try:
            while True:
                screen.erase()
                self.draw_grid(screen)
                self.draw_borders(screen)
                screen.refresh()

                key = screen.getch()

                if key in (ord("q"), ord("Q"), 27):
                    break

                if self.life.is_max_generations_exceeded or not self.life.is_changing:
                    break

                self.life.step()
        finally:
            screen.keypad(False)
            curses.nocbreak()
            curses.echo()
        curses.endwin()
