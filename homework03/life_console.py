import curses

from life import GameOfLife
from ui import UI


# Консольная версия показывает то же поле символами в терминале.
class Console(UI):
    def draw_borders(self, screen) -> None:
        # Рисуем рамку по краям терминала.
        screen.border()

    def draw_grid(self, screen) -> None:
        # Оставляем место под рамку. Живая клетка выводится знаком #, пустая — пробелом.
        height, width = screen.getmaxyx()
        for row, cells in enumerate(self.life.curr_generation[: max(0, height - 2)], start=1):
            line = "".join("#" if alive else " " for alive in cells[: max(0, width - 2)])
            if line:
                screen.addstr(row, 1, line)

    def run(self) -> None:
        # Подготавливаем терминал к игре и восстанавливаем обычный режим после выхода.
        curses.wrapper(self._play)

    def _play(self, screen) -> None:
        # Ждём клавишу до 100 мс, чтобы поколения сменялись и без нажатий.
        screen.timeout(100)
        while True:
            screen.erase()
            self.draw_borders(screen)
            self.draw_grid(screen)
            screen.refresh()
            # Нажатие q, Q или Esc (код 27) завершает игровой цикл и возвращает управление в терминал.
            if screen.getch() in (ord("q"), ord("Q"), 27):
                return
            if self.life.is_max_generations_exceeded or not self.life.is_changing:
                return
            self.life.step()


if __name__ == "__main__":
    Console(GameOfLife((24, 80))).run()
