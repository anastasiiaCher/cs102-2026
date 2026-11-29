import curses
import time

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
        for i, row in enumerate(self.life.curr_generation):
            for j, cell in enumerate(row):
                if cell == 1:
                    screen.addstr(i + 1, j + 1, "*")

    def run(self) -> None:
        screen = curses.initscr()
        curses.curs_set(0)
        running = True
        while running:
            screen.clear()
            self.draw_borders(screen)
            self.draw_grid(screen)
            screen.refresh()

            self.life.step()
            time.sleep(0.5)

            if (
                self.life.is_max_generations_exceeded
                or not self.life.is_changing
            ):
                running = False
        curses.endwin()
if __name__ == "__main__":
    life = GameOfLife((8, 40), max_generations=50)
    ui = Console(life)
    ui.run()