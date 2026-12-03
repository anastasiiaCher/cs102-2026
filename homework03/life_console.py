import curses
import time

from life import GameOfLife
from ui import UI


class Console(UI):
    def __init__(self, life: GameOfLife) -> None:
        super().__init__(life)

    def draw_borders(self, screen) -> None:
        screen.border(0)

    def draw_grid(self, screen) -> None:
        for r in range(self.life.rows):
            for c in range(self.life.cols):
                # Используем '█' для живых, ' ' для мертвых. Умножаем на 2 для пропорций.
                char = "█" if self.life.curr_generation[r][c] else " "
                try:
                    screen.addstr(r + 1, c * 2 + 1, char * 2)
                except curses.error:
                    pass  # Игнорируем ошибки выхода за границы экрана терминала

    def run(self) -> None:
        screen = curses.initscr()
        curses.curs_set(0)  # Скрыть курсор
        screen.nodelay(True)  # Не блокировать выполнение при отсутствии ввода

        try:
            while True:
                screen.clear()
                self.draw_borders(screen)
                self.draw_grid(screen)
                screen.refresh()

                # Проверка завершения игры
                if not self.life.is_changing or self.life.is_max_generations_exceeded:
                    break

                # Выход по нажатию клавиши 'q'
                key = screen.getch()
                if key == ord("q"):
                    break

                self.life.step()
                time.sleep(0.1)  # Задержка для визуализации
        finally:
            curses.endwin()
