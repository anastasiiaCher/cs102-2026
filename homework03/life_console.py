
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
        for row in range(self.life.rows):
            for col in range(self.life.cols):
                y = row + 1
                x = col * 2 + 1

                if self.life.curr_generation[row][col] == 1:
                    symbol = "[]"
                else:
                    symbol = "  "

                try:
                    screen.addstr(y, x, symbol)
                except curses.error:
                    pass

    def run(self) -> None:
        """Запустить консольную версию игры."""
        screen = curses.initscr()

        try:
            curses.noecho()
            curses.cbreak()
            screen.keypad(True)
            screen.timeout(300)

            while (
                not self.life.is_max_generations_exceeded
                and self.life.is_changing
            ):
                screen.erase()

                self.draw_borders(screen)
                self.draw_grid(screen)

                screen.addstr(0, 2, " Q - exit ")
                screen.refresh()

                key = screen.getch()

                if key in (ord("q"), ord("Q")):
                    break

                self.life.step()

        finally:
            screen.keypad(False)
            curses.echo()
            curses.nocbreak()
            curses.endwin()
