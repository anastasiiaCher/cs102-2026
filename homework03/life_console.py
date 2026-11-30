import curses
import pathlib
import time

from life import GameOfLife
from ui import UI


class Console(UI):
    def __init__(self, life: GameOfLife) -> None:
        super().__init__(life)

    def draw_borders(self, screen) -> None:
        """Отобразить рамку."""
        width = self.life.cols
        height = self.life.rows

        # Верхняя и нижняя горизонтальные линии
        screen.addstr(0, 0, "+" + "-" * width + "+")
        screen.addstr(height + 1, 0, "+" + "-" * width + "+")

        # Вертикальные линии слева и справа
        for row in range(height):
            screen.addstr(row + 1, 0, "|")
            screen.addstr(row + 1, width + 1, "|")

    def draw_grid(self, screen) -> None:
        """Отобразить состояние клеток."""
        for row in range(self.life.rows):
            for col in range(self.life.cols):
                if self.life.curr_generation[row][col] == 1:
                    char = "O"
                else:
                    char = " "
                screen.addstr(row + 1, col + 1, char)

    def run(self) -> None:
        screen = curses.initscr()
        try:
            self.draw_borders(screen)

            while self.life.is_changing and not self.life.is_max_generations_exceeded:
                self.draw_grid(screen)
                screen.refresh()
                time.sleep(0.4)
                self.life.step()
        finally:
            curses.endwin()


if __name__ == "__main__":
    life = GameOfLife.from_file(pathlib.Path("grid.txt"))
    console = Console(life)
    console.run()
