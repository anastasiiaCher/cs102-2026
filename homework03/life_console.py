import curses

from life import GameOfLife
from ui import UI


class Console(UI):
    def __init__(self, life: GameOfLife) -> None:
        super().__init__(life)

    def draw_borders(self, screen) -> None:
        """Отобразить рамку."""
        rows = self.life.rows  # self.live из ui берем
        cols = self.life.cols

        screen.addstr(
            0, 0, "+" + "-" * cols + "+"
        )  # рисуем верх. границу с помощью функции из библио curses: screen.addstr(номер_строки, номер_столбца, текст)
        screen.addstr(rows + 1, 0, "+" + "-" * cols + "+")  # рисуем ниж. границу

        for row in range(1, rows + 1):  # боковые линии рисуем
            screen.addstr(row, 0, "|")
            screen.addstr(row, cols + 1, "|")

    def draw_grid(self, screen) -> None:
        """Отобразить состояние клеток."""
        for row in range(self.life.rows):  # проходим по строкам и столбцам
            for col in range(self.life.cols):
                if self.life.curr_generation[row][col] == 1:
                    screen.addstr(
                        row + 1, col + 1, "O"
                    )  # добавляем +1 к столб и ряд, потому что координаты матрицы начинаются с (0, 0), а в терминале на позиции (0, 0) уже находится верхняя рамка (если клетка живая - пишем O)
                else:
                    screen.addstr(row + 1, col + 1, " ")  # если мертва клетка - пробел

    def run(self) -> None:
        screen = curses.initscr()  # получаем объект экрана, с которым дальше будем работать
        # PUT YOUR CODE HERE
        try:
            curses.noecho()  # отключаем автоматическое отображение нажатых клавиш (типа q вводим - оно это не выводит а заканчивает просто)
            curses.cbreak()  # позволяем получать нажатия клавиш сразу, не ожидая Enter.
            screen.keypad(True)  # включаем обработку специальных клавиш клавиатуры.
            screen.timeout(
                100
            )  # устанавливаем ожидание клавиши на 100 миллисекунд, чтобы машина не ждала что пользователь что-то напишет, а просто продолжала степить, пока не брейкниться

            while True:  # Пока не сработает одно из условий выхода
                screen.clear()  # стираем предыдущее изображение, чтобы нарисовать новое поколение.

                self.draw_borders(screen)  # вызываем наши два метода отрисовки
                self.draw_grid(screen)

                screen.refresh()  # обновляем экран

                key = screen.getch()  # считываем нажатую клавишу

                if key == ord("q") or key == ord(
                    "Q"
                ):  # (ord тк getch() возвращает числовой код) Если пользователь нажал Q - завершаем цикл
                    break

                if (
                    not self.life.is_changing  # проверяем нужно ли остановиться
                    or self.life.is_max_generations_exceeded
                ):
                    break

                self.life.step()

        finally:  # возвращаем терминал в обычный режим (делаем трай и файнали чтобы даже если ошибка - блок сработал)
            screen.keypad(False)  # Отключает обработку специальных клавиш, которую мы включали вначале
            curses.nocbreak()  # Отменяет режим cbreak()
            curses.echo()  # Возвращает автоматическое отображение нажатых клавиш

            curses.endwin()  # Завершает работу curses и восстанавливает обычный режим терминала.
