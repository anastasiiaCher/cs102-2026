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
        for i in range(self.life.rows):
            for j in range(self.life.cols):
                if self.life.curr_generation[i][j] == 1:
                    symbol = "#"
                else:
                    symbol = " "
                screen.addstr(i + 1, j + 1, symbol)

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

                if screen.getch() == ord("k"):
                    break

                if not self.life.is_changing or self.life.is_max_generations_exceeded:
                    break

                curses.napms(200)
                self.life.step()

        finally:
            curses.endwin()


if __name__ == "__main__":
    life = GameOfLife((15, 30), max_generations=100)
    ui = Console(life)
    ui.run()
