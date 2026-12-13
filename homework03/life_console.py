"""
Игра в жизнь в консоли.
"""

import curses
import time

from life import GameOfLife
from ui import UI


class Console(UI):
    """Класс для игры в жизнь в консоли"""

    def __init__(self, life: GameOfLife) -> None:
        super().__init__(life)

    def draw_borders(self, screen) -> None:
        """Отобразить рамку."""
        screen.border(0)

    def draw_grid(self, screen) -> None:
        """Отобразить состояние клеток."""
        for row in range(self.life.rows):
            for col in range(self.life.cols):
                symbol = "*" if self.life.curr_generation[row][col] == 1 else " "
                try:
                    screen.addch(row + 1, col + 1, symbol)
                except curses.error:
                    pass

    def run(self) -> None:
        screen = curses.initscr()
        curses.curs_set(0)
        screen.nodelay(True)
        try:
            while True:
                key = screen.getch()
                if key == ord("q") or key == ord("Q"):
                    break

                screen.clear()
                self.draw_borders(screen)
                self.draw_grid(screen)
                screen.refresh()

                if not self.life.is_changing or self.life.is_max_generations_exceeded:
                    time.sleep(1)  # пауза перед выходом, чтобы увидеть финальный кадр
                    break

                self.life.step()
                time.sleep(0.2)
        finally:
            curses.endwin()


if __name__ == "__main__":
    life = GameOfLife((24, 80), max_generations=50)
    ui = Console(life)
    ui.run()
