import curses
import time

from life import GameOfLife
from ui import UI


class Console(UI):
    def __init__(self, life: GameOfLife) -> None:
        super().__init__(life)

    def draw_borders(self, screen) -> None:
        screen.border(0)

    def draw_grid(self, screen) -> None:
        max_y, max_x = screen.getmaxyx()
        for row in range(self.life.rows):
            for col in range(self.life.cols):
                if row + 1 < max_y - 1 and col + 1 < max_x - 1:
                    char = "*" if self.life.curr_generation[row][col] == 1 else " "
                    screen.addch(row + 1, col + 1, char)

    def run(self) -> None:
        screen = curses.initscr()
        curses.noecho()
        curses.curs_set(0)
        screen.nodelay(True)
        try:
            running = True
            while running and self.life.is_changing and not self.life.is_max_generations_exceeded:
                screen.clear()
                self.draw_borders(screen)
                self.draw_grid(screen)
                screen.refresh()

                key = screen.getch()
                if key == ord("q") or key == ord("Q"):
                    running = False

                self.life.step()
                time.sleep(0.1)
        finally:
            curses.endwin()


if __name__ == "__main__":
    life = GameOfLife((20, 40), max_generations=50)
    ui = Console(life)
    ui.run()
