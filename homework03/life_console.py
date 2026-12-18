import curses

from life import GameOfLife
from ui import UI


class Console(UI):
    def __init__(self, life: GameOfLife) -> None:
        super().__init__(life)

    def draw_borders(self, screen) -> None:
        """ Отобразить рамку. """
        # Рамка вокруг поля: по одной клетке сверху, снизу, слева и справа
        height = self.life.rows + 2
        width = self.life.cols + 2
        for x in range(width):
            screen.addch(0, x, "-")
            screen.addch(height - 1, x, "-")
        for y in range(height):
            screen.addch(y, 0, "|")
            screen.addch(y, width - 1, "|")
        screen.addch(0, 0, "+")
        screen.addch(0, width - 1, "+")
        screen.addch(height - 1, 0, "+")
        screen.addch(height - 1, width - 1, "+")

    def draw_grid(self, screen) -> None:
        """ Отобразить состояние клеток. """
        for row in range(self.life.rows):
            for col in range(self.life.cols):
                if self.life.curr_generation[row][col] == 1:
                    symbol = "*"
                else:
                    symbol = " "
                # +1, потому что строка 0 и столбец 0 экрана заняты рамкой
                screen.addch(row + 1, col + 1, symbol)

    def run(self) -> None:
        screen = curses.initscr()
        curses.noecho()  # нажатые клавиши не печатаются на экране
        curses.curs_set(0)  # прячем курсор
        screen.nodelay(True)  # getch не ждёт нажатия, а сразу возвращает -1

        running = True
        while running:
            # Выход из игры по клавише q
            key = screen.getch()
            if key == ord("q"):
                running = False

            screen.clear()
            self.draw_borders(screen)
            self.draw_grid(screen)
            screen.addstr(
                self.life.rows + 2,
                0,
                f"Поколение: {self.life.generations}. Выход: q",
            )
            screen.refresh()

            # Шаг делаем, пока игра меняется и не достигнут лимит поколений
            if self.life.is_changing and not self.life.is_max_generations_exceeded:
                self.life.step()

            curses.napms(200)  # пауза 200 мс между кадрами

        curses.curs_set(1)
        curses.echo()
        curses.endwin()


if __name__ == "__main__":
    life = GameOfLife((20, 60), max_generations=50)
    ui = Console(life)
    ui.run()
