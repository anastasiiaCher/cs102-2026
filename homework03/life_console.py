"""Консольная версия игры «Жизнь». Для выхода нажмите q."""

import curses

from life import GameOfLife
from ui import UI


class Console(UI):
    """Показать поле в терминале."""

    def draw_borders(self, screen: "curses.window") -> None:
        """Отобразить рамку."""
        screen.box()

    def draw_grid(self, screen: "curses.window") -> None:
        """Вывести клетки внутри рамки."""
        height, width = screen.getmaxyx()
        if height <= 2 or width <= 2:
            return
        for row, cells in enumerate(self.life.curr_generation[: height - 2]):
            line = "".join("#" if cell else " " for cell in cells)
            screen.addnstr(row + 1, 1, line, width - 2)

    def _play(self, screen: "curses.window") -> None:
        """Обновлять поле до остановки игры или нажатия q."""
        screen.timeout(150)
        while True:
            screen.erase()
            self.draw_borders(screen)
            self.draw_grid(screen)
            screen.refresh()
            if screen.getch() == ord("q"):
                return
            if self.life.is_max_generations_exceeded or not self.life.is_changing:
                return
            self.life.step()

    def run(self) -> None:
        """Запустить игру и восстановить терминал после выхода."""
        curses.wrapper(self._play)


if __name__ == "__main__":
    Console(GameOfLife((18, 50))).run()
