"""Консольная версия. Для выхода нажмите Q или Esc."""

from __future__ import annotations

import curses

from life import GameOfLife
from ui import UI


class Console(UI):
    """Показать поле в терминале."""

    def __init__(self, life: GameOfLife) -> None:
        super().__init__(life)

    def draw_borders(self, screen: curses.window) -> None:
        """Нарисовать рамку и подсказку."""
        screen.border()
        title = f" Q / Esc | {self.life.generations} "
        screen.addnstr(0, 1, title, screen.getmaxyx()[1] - 2)

    def draw_grid(self, screen: curses.window) -> None:
        """Вывести видимую часть поля внутри рамки."""
        height, width = screen.getmaxyx()
        for i, row in enumerate(self.life.curr_generation[: height - 2]):
            line = "".join("#" if cell else " " for cell in row)
            screen.addnstr(i + 1, 1, line, width - 2)

    def _play(self, screen: curses.window) -> None:
        screen.timeout(150)
        while True:
            screen.erase()
            if min(screen.getmaxyx()) >= 3:
                self.draw_borders(screen)
                self.draw_grid(screen)
            screen.refresh()
            if screen.getch() in (ord("q"), ord("Q"), 27):
                break
            if not self.life.is_changing or self.life.is_max_generations_exceeded:
                break
            self.life.step()

    def run(self) -> None:
        """Восстановить терминал после выхода через wrapper."""
        curses.wrapper(self._play)


if __name__ == "__main__":
    Console(GameOfLife((18, 50), max_generations=100)).run()
