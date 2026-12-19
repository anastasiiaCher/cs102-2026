import curses
import shutil

from life import GameOfLife
from ui import UI


class Console(UI):
    def __init__(self, life: GameOfLife) -> None:
        super().__init__(life)

    def draw_borders(self, screen) -> None:
        """Отобразить рамку."""
        rows = self.life.rows
        cols = self.life.cols
        screen.addstr(0, 0, "+" + "-" * cols + "+")
        for i in range(rows):
            screen.addstr(i + 1, 0, "|")
            screen.addstr(i + 1, cols + 1, "|")
        screen.addstr(rows + 1, 0, "+" + "-" * cols + "+")

    def draw_grid(self, screen) -> None:
        """Отобразить состояние клеток."""
        for i in range(self.life.rows):
            for j in range(self.life.cols):
                if self.life.curr_generation[i][j] == 1:
                    screen.addstr(i + 1, j + 1, "*")
                else:
                    screen.addstr(i + 1, j + 1, " ")

    def run(self) -> None:
        screen = curses.initscr()
        curses.noecho()
        curses.curs_set(0)
        screen.timeout(200)
        max_y, max_x = screen.getmaxyx()
        if max_y < self.life.rows + 3 or max_x < self.life.cols + 2:
            curses.endwin()
            print(
                "Терминал слишком маленький: нужно хотя бы "
                f"{self.life.rows + 3} строк и "
                f"{self.life.cols + 2} символов"
            )
            return
        try:
            running = True
            while running:
                screen.clear()
                self.draw_borders(screen)
                self.draw_grid(screen)
                screen.addstr(
                    self.life.rows + 2,
                    0,
                    f"Generation: {self.life.generations}. Press q to quit",
                )
                screen.refresh()
                key = screen.getch()
                if key == ord("q"):
                    running = False
                elif (
                    self.life.is_changing
                    and not self.life.is_max_generations_exceeded
                ):
                    self.life.step()
        finally:
            curses.endwin()


if __name__ == "__main__":
    width, height = shutil.get_terminal_size()
    life = GameOfLife((height - 3, width - 2), max_generations=200)
    ui = Console(life)
    ui.run()
