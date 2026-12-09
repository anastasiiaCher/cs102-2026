"""Консольный интерфейс игры Жизнь."""

import curses
import time

from life import GameOfLife
from ui import UI


class Console(UI):
    """Консольная версия игры."""

    def __init__(self, life: GameOfLife) -> None:
        super().__init__(life)

    def draw_borders(self, screen) -> None:
        """Отобразить рамку вокруг игрового поля."""
        rows = self.life.rows
        cols = self.life.cols

        screen.addch(0, 0, curses.ACS_ULCORNER)
        screen.addch(0, cols + 1, curses.ACS_URCORNER)
        screen.addch(rows + 1, 0, curses.ACS_LLCORNER)
        screen.addch(rows + 1, cols + 1, curses.ACS_LRCORNER)

        for x in range(1, cols + 1):
            screen.addch(0, x, curses.ACS_HLINE)
            screen.addch(rows + 1, x, curses.ACS_HLINE)

        for y in range(1, rows + 1):
            screen.addch(y, 0, curses.ACS_VLINE)
            screen.addch(y, cols + 1, curses.ACS_VLINE)

    def draw_grid(self, screen) -> None:
        """Отобразить состояние клеток."""
        for row in range(self.life.rows):
            for col in range(self.life.cols):
                cell = self.life.curr_generation[row][col]
                char = "█" if cell == 1 else " "
                screen.addstr(row + 1, col + 1, char)

    def run(self) -> None:
        """Запустить консольную версию игры."""
        screen = curses.initscr()

        curses.curs_set(0)
        screen.nodelay(True)

        while self.life.is_changing and not self.life.is_max_generations_exceeded:
            screen.clear()
            self.draw_borders(screen)
            self.draw_grid(screen)
            screen.refresh()

            if screen.getch() == ord("q"):
                break

            self.life.step()
            time.sleep(0.1)  # пауза

        curses.endwin()


if __name__ == "__main__":
    # Получаем размер терминала
    screen = curses.initscr()
    max_y, max_x = screen.getmaxyx()
    curses.endwin()  # Закрываем временный экран

    # Ограничиваем размер поля (минус 2 на рамку)
    rows = min(24, max_y - 2)
    cols = min(80, max_x - 2)

    life = GameOfLife((rows, cols), max_generations=50)
    ui = Console(life)
    ui.run()
