import curses

from life import GameOfLife
from ui import UI


class Console(UI):
    """Представлять игру в текстовом терминале."""

    def draw_borders(self, screen) -> None:
        """Отобразить рамку игрового поля."""
        screen.border()

    def draw_grid(self, screen) -> None:
        """Отобразить состояние клеток."""
        height, width = screen.getmaxyx()
        for row in range(min(self.life.rows, height - 2)):
            for col in range(min(self.life.cols, width - 2)):
                if self.life.curr_generation[row][col]:
                    screen.addch(row + 1, col + 1, "*")

    def _play(self, screen) -> None:
        screen.timeout(100)
        while True:
            screen.erase()
            self.draw_borders(screen)
            self.draw_grid(screen)
            screen.refresh()
            if screen.getch() in (ord("q"), ord("Q"), 27):
                return
            if (
                self.life.is_max_generations_exceeded
                or not self.life.is_changing
            ):
                return
            self.life.step()

    def run(self) -> None:
        """Запустить консольный интерфейс."""
        curses.wrapper(self._play)


if __name__ == "__main__":
    Console(GameOfLife((24, 80), max_generations=50)).run()
