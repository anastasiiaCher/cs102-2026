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
        visible_rows = max(0, height - 2)
        visible_cols = max(0, width - 2)

        for row_index, row in enumerate(self.life.curr_generation[:visible_rows]):
            cells = row[:visible_cols]
            line = "".join("*" if cell == 1 else " " for cell in cells)
            screen.addstr(row_index + 1, 1, line)
        

    def run(self) -> None:
        screen = curses.initscr()
        curses.noecho()
        curses.cbreak()
        screen.timeout(200)

        while True:
            screen.erase()
            self.draw_borders(screen)
            self.draw_grid(screen)
            screen.refresh()

            key = screen.getch()
            if key == ord("q"):
                break

            if not self.life.is_changing or self.life.is_max_generations_exceeded:
                break

            self.life.step()
        curses.endwin()
