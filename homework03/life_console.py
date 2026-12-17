import curses

from life import GameOfLife
from ui import UI


class Console(UI):
    def __init__(self, life: GameOfLife) -> None:
        super().__init__(life)

    def draw_borders(self, screen) -> None:
        """Отобразить рамку."""
        line = "+" + "-" * self.life.cols + "+"
        screen.addstr(0, 0, line)
        for row in range(self.life.rows):
            screen.addstr(row + 1, 0, "|")
            screen.addstr(row + 1, self.life.cols + 1, "|")
        screen.addstr(self.life.rows + 1, 0, line)

    def draw_grid(self, screen) -> None:
        """Отобразить состояние клеток."""
        for row in range(self.life.rows):
            for col in range(self.life.cols):
                char = "*" if self.life.curr_generation[row][col] == 1 else " "
                screen.addstr(row + 1, col + 1, char)

    def run(self) -> None:
        screen = curses.initscr()
        curses.noecho()
        curses.cbreak()
        screen.timeout(200)
        try:
            while True:
                screen.erase()
                self.draw_borders(screen)
                self.draw_grid(screen)
                finished = not self.life.is_changing or self.life.is_max_generations_exceeded
                status = "Game over. " if finished else ""
                screen.addstr(self.life.rows + 2, 0, status + "Press q to quit")
                screen.refresh()

                if screen.getch() == ord("q"):
                    break
                if not finished:
                    self.life.step()
        finally:
            curses.endwin()


if __name__ == "__main__":
    ui = Console(GameOfLife((20, 60), max_generations=50))
    ui.run()
