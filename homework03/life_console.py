"""
Текстовый интерфейс игры "Жизнь"
"""

import curses

from life import GameOfLife
from ui import UI


class Console(UI):
    """
    Класс для создания текстового интерфейса
    """

    def __init__(self, life: GameOfLife) -> None:
        super().__init__(life)

    def draw_borders(self, screen) -> None:
        """Отобразить рамку."""
        screen.border()

    def draw_grid(self, screen) -> None:
        """Отобразить состояние клеток."""
        max_y, max_x = screen.getmaxyx()
        for row in range(self.life.rows):
            for col in range(self.life.cols):
                if row + 1 >= max_y - 1 or col + 1 >= max_x - 1:
                    continue
                # ставим "*", если клетка живая и пробел " ", если мёртвая
                symbol = "*" if self.life.curr_generation[row][col] else " "
                # сдвиг на + 1 нужен, чтобы не затирать верхнюю и левую границы рамки
                screen.addch(row + 1, col + 1, symbol)

    def run(self) -> None:
        """Запустить игру"""
        screen = curses.initscr()
        try:
            curses.noecho()  # отключает отображение нажатых клавиш в консоли
            curses.cbreak()  # программа получает нажатия клавиш сразу, не дожидаясь нажатия Enter
            if hasattr(curses, "set_escdelay"):
                curses.set_escdelay(25)
            try:
                curses.curs_set(0)  # скрывает мигающий курсор
            except curses.error:
                pass

            screen.refresh()

            max_y, max_x = screen.getmaxyx()  # получаем размер окна
            height = min(self.life.rows + 2, max_y)
            width = min(self.life.cols + 2, max_x)
            win = curses.newwin(height, width, 0, 0)  # создаем окно
            win.timeout(200)

            while True:
                self.draw_borders(win)
                self.draw_grid(win)
                win.refresh()

                key = win.getch()
                if key == 27:  # Выход из игры по клавише escape
                    break

                if not self.life.is_changing or self.life.is_max_generations_exceeded:
                    break

                self.life.step()
        finally:
            # откатываем настройки консоли к изначальным
            curses.nocbreak()
            curses.echo()
            curses.endwin()


if __name__ == "__main__":
    game = GameOfLife((24, 80), max_generations=50)
    console = Console(game)
    console.run()
