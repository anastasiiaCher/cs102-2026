import curses

from life import GameOfLife
from ui import UI


class Console(UI):
    def __init__(self, life: GameOfLife) -> None:
        super().__init__(life)

    def draw_borders(self, screen) -> None:
        """Отобразить рамку."""
        # screen.border() рисует рамку по краю всего окна терминала символами псевдографики
        screen.border()

    def draw_grid(self, screen) -> None:
        """Отобразить состояние клеток."""
        max_y, max_x = screen.getmaxyx()
        for row in range(self.life.rows):
            for col in range(self.life.cols):
                # Сдвиг на 1 нужен, чтобы клетки лежали внутри рамки, а не поверх неё
                y, x = row + 1, col + 1
                # Последние строка и столбец окна заняты рамкой, а запись за границу окна
                # вызывает ошибку curses, поэтому клетки, которые не влезли, пропускаем
                if y >= max_y - 1 or x >= max_x - 1:
                    continue
                # Живая клетка это звёздочка, мёртвая пробел
                screen.addch(y, x, "*" if self.life.curr_generation[row][col] else " ")

    def run(self) -> None:
        screen = curses.initscr()
        # Не печатать на экране нажатые клавиши
        curses.noecho()
        # Отдавать нажатия сразу, а не после Enter
        curses.cbreak()
        # Спрятать мигающий курсор
        curses.curs_set(0)
        # getch() не ждёт нажатия: если клавиши не было, сразу вернёт -1
        screen.nodelay(True)
        try:
            while True:
                # Стираем прошлый кадр и рисуем новый: рамку, затем клетки
                screen.erase()
                self.draw_borders(screen)
                self.draw_grid(screen)
                # Все изменения копятся в памяти, на экран они попадают только по refresh()
                screen.refresh()
                # Пауза между поколениями, 100 мс
                curses.napms(100)
                # Выход по клавише q. За время паузы нажатие успевает накопиться в буфере
                if screen.getch() == ord("q"):
                    break
                self.life.step()
                # Игра заканчивается, если поле застыло (или вымерло) либо достигнут лимит поколений
                if not self.life.is_changing or self.life.is_max_generations_exceeded:
                    break
        finally:
            # Возвращаем терминал в обычный режим, даже если произошла ошибка или Ctrl+C,
            # иначе после выхода консоль останется "сломанной" (без эха, без курсора)
            curses.curs_set(1)
            curses.nocbreak()
            curses.echo()
            curses.endwin()
