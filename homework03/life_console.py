import curses
import typing as tp

from life import GameOfLife
from ui import UI


class Console(UI):
    def __init__(self, life: GameOfLife) -> None:
        super().__init__(life)

    def draw_borders(self, screen: tp.Any) -> None:
        """Рисует рамку терминала и подсказку для выхода."""
        screen.border()
        height, width = screen.getmaxyx()
        if width > 5:
            screen.addnstr(0, 2, f" Life: {self.life.generations} ", width - 4)
            screen.addnstr(height - 1, 2, " Q / Esc: exit ", width - 4)

    def draw_grid(self, screen: tp.Any) -> None:
        """Печатает живые клетки внутри рамки, обрезая поле по размеру терминала."""
        height, width = screen.getmaxyx()
        for row in range(min(self.life.rows, max(0, height - 2))):
            for col in range(min(self.life.cols, max(0, width - 2))):
                screen.addch(row + 1, col + 1, "O" if self.life.curr_generation[row][col] else " ")

    def _run(self, screen: tp.Any) -> None:
        """Обновляет поле до остановки игры или нажатия Q/Esc."""
        screen.keypad(True)
        screen.timeout(100)
        try:
            curses.curs_set(0)
        except curses.error:
            pass
        while True:
            screen.erase()
            self.draw_borders(screen)
            self.draw_grid(screen)
            screen.refresh()
            if screen.getch() in (ord("q"), ord("Q"), 27):
                break
            if self.life.is_max_generations_exceeded or not self.life.is_changing:
                break
            self.life.step()

    def run(self) -> None:
        """Запускает curses и восстанавливает терминал после выхода или ошибки."""
        curses.wrapper(self._run)


if __name__ == "__main__":
    Console(GameOfLife((20, 60), max_generations=100)).run()
