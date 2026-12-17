import curses

from life import GameOfLife
from ui import UI


class Console(UI):
    def __init__(self, life: GameOfLife) -> None:
        super().__init__(life)

    def draw_borders(self, screen) -> None:
        """Отобразить рамку."""
        screen.border(0)
        screen.refresh()

    def draw_grid(self, screen) -> None:
        """Отобразить состояние клеток."""
        for row in range(self.life.rows):
            for col in range(self.life.cols):
                char = "#" if self.life.curr_generation[row][col] == 1 else " "
                # +1, чтобы не наезжать на рамку
                screen.addch(row + 1, col + 1, char)
        screen.refresh()

    def run(self) -> None:
        screen = curses.initscr()
        curses.curs_set(0)  # Скрыть курсор
        screen.nodelay(True)  # Неблокирующий ввод (ВАЖНО!)
        screen.keypad(True)  # Включить спецклавиши

        try:
            while True:
                screen.clear()
                self.draw_borders(screen)
                self.draw_grid(screen)
                screen.refresh()

                # Проверяем условия завершения игры после отрисовки
                if not self.life.is_changing or self.life.is_max_generations_exceeded:
                    break

                # Проверяем, нажата ли клавиша
                key = screen.getch()
                if key == ord("q") or key == ord("Q") or key == 27:  # 27 — это ESC
                    break  # Выходим из цикла

                self.life.step()
                curses.napms(200)  # Пауза 200 мс
        finally:
            curses.endwin()  # Возвращаем терминал в нормальное состояние
