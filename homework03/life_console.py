import curses

from life import GameOfLife
from ui import UI


class Console(UI):
    def __init__(self, life: GameOfLife) -> None:
        super().__init__(life)

    def draw_borders(self, screen) -> None:
        """ Отобразить рамку. """
        screen.border()

    def draw_grid(self, screen) -> None:
        """ Отобразить состояние клеток. """
        for i in range(self.life.rows):
            for j in range(self.life.cols):

                if self.life.curr_generation[i][j] == 1:
                    symbol = "#"
                else:
                    symbol = " "

                screen.addstr(i + 1, j + 1, symbol)

    def run(self) -> None:
        screen = curses.initscr()

        try:
            curses.noecho()
            curses.cbreak()
            screen.timeout(200)

            while True:
                # Очищаем экран
                screen.clear()

                # Отрисовываем рамку
                self.draw_borders(screen)

                # Отрисовываем клетки
                self.draw_grid(screen)

                # Обновляем экран
                screen.refresh()

                # Получаем нажатую клавишу
                key = screen.getch()

                # Завершаем игру при нажатии q
                if key == ord("q"):
                    break

                # Проверяем условия завершения игры
                if not self.life.is_changing or self.life.is_max_generations_exceeded:
                    break

                # Переходим к следующему поколению
                self.life.step()

        finally:
            curses.endwin()


if __name__ == "__main__":
    game = GameOfLife((15, 40), max_generations=100)
    console = Console(game)
    console.run()