import curses
# добавляем модуль, чтобы была небольшая задержка
# между сменой поколений
import time 

from life import GameOfLife
from ui import UI


class Console(UI):
    def __init__(self, life: GameOfLife) -> None:
        super().__init__(life)

    def draw_borders(self, screen) -> None:
        """ Отобразить рамку. """
        # библиотека содержит метод, 
        # чтобы нарисовать рамку по краям терминала
        screen.border()

    def draw_grid(self, screen) -> None:
        """ Отобразить состояние клеток. """
        # получаем высоту и ширину терминала в символах
        height, width = screen.getmaxyx()
        # перебираем клетки, но учитываем размеры терминала
        for row in range(min(self.life.rows, height - 2)):
            for col in range(min(self.life.cols, width - 2)):
                # если клетка живая отображаем звездочку
                if self.life.curr_generation[row][col]:
                    symbol = "*"
                # иначе пробел
                else:
                    symbol = " "
            # рисуем символ в указанных координатах
                screen.addch(row + 1, col + 1, symbol)
            # добавляем единицу, чтобы не закрасить рамку

    def run(self) -> None:
        # создаем экран для игры
        screen = curses.initscr()
        
        try:
            # скрываем вводимые символы
            curses.noecho()
            # не ждем нажатия клавиши
            screen.nodelay(True)

            while True:
                # очищает экран
                screen.clear()
            # рисуем границы и состояние клеток
                self.draw_borders(screen)
                self.draw_grid(screen)
            # показываем нарисованное поле
                screen.refresh()
            # если нажимаем определенную клавишу выходим
                if screen.getch() == ord("q"):
                   break
            # если игра не меняется,
            # или вышли за предел генерации тоже останавливаемся
                if (not self.life.is_changing
                        or self.life.is_max_generations_exceeded):
                    break
            # а пока запускаем игру с небольшой задержкой
                self.life.step()
                time.sleep(0.1)

        finally:
            # возвращаем терминал в обычное состояние
            curses.endwin()
