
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
                if self.life.curr_generation[row][col] == 1:
                    screen.addstr(row + 1, col + 1, "O")
                else:
                    screen.addstr(row + 1, col + 1, " ")

    def run(self) -> None:
        screen = curses.initscr()

        try:
            curses.curs_set(0)
            screen.nodelay(True)
            screen.keypad(True)

            while True:
                screen.clear()

                self.draw_borders(screen)
                self.draw_grid(screen)

                screen.refresh()

                key = screen.getch()

                # Выход по q или Q
                if key in (ord("q"), ord("Q")):
                    break

                self.life.step()
                curses.napms(300)

        finally:
            curses.endwin()


if __name__ == "__main__":
    life = GameOfLife((10, 15))
    game = Console(life)
    game.run()
