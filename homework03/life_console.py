import curses

from life import GameOfLife
from ui import UI


class Console(UI):
    def __init__(self, life: GameOfLife) -> None:
        super().__init__(life)

    def draw_borders(self, screen) -> None:
        """Отобразить рамку."""
        screen.border()

    def draw_grid(self, screen) -> None:
        """Отобразить состояние клеток."""
        for i in range(self.life.rows):
            for j in range(self.life.cols):
                if self.life.curr_generation[i][j] == 1:
                    symbol = "*"
                else:
                    symbol = " "
                try:
                    # +1, чтобы не затирать рамку
                    screen.addch(i + 1, j + 1, symbol)
                except curses.error:
                    pass  # терминал меньше поля, лишнее не рисуем

    def run(self) -> None:
        screen = curses.initscr()
        curses.noecho()
        curses.curs_set(0)
        screen.nodelay(True)  # getch() не ждёт нажатия клавиши
        try:
            running = True
            while running:
                screen.clear()
                self.draw_borders(screen)
                self.draw_grid(screen)
                screen.refresh()

                if screen.getch() == ord("q"):  # выход по клавише q
                    running = False

                if (
                        not self.life.is_changing
                        or self.life.is_max_generations_exceeded
                ):
                    running = False
                else:
                    self.life.step()
                curses.napms(100)  # пауза 100 мс между кадрами
        finally:
            curses.endwin()


if __name__ == "__main__":
    life = GameOfLife((24, 80), max_generations=50)
    Console(life).run()
