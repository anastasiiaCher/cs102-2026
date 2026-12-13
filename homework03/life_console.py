import curses

from life import GameOfLife
from ui import UI


class Console(UI):
    def __init__(self, life: GameOfLife) -> None:
        super().__init__(life)

    def draw_borders(self, screen) -> None:
        """Отобразить рамку."""
        line = "+" + "-" * self.life.cols + "+"
        screen.addstr(0, 0, line)
        for row in range(self.life.rows):
            screen.addstr(row + 1, 0, "|")
            screen.addstr(row + 1, self.life.cols + 1, "|")
        screen.addstr(self.life.rows + 1, 0, line)

    def draw_grid(self, screen) -> None:
        """Отобразить состояние клеток."""
        for row in range(self.life.rows):
            for col in range(self.life.cols):
                if self.life.curr_generation[row][col] == 1:
                    char = "*"
                else:
                    char = " "
                # +1, потому что первую строку и столбец занимает рамка
                screen.addstr(row + 1, col + 1, char)

    def run(self) -> None:
        screen = curses.initscr()
        curses.noecho()  # нажатые клавиши не печатаются
        curses.curs_set(0)  # прячем курсор
        screen.nodelay(True)  # getch не ждет нажатия

        # выход по клавише q
        while screen.getch() != ord("q"):
            screen.clear()
            self.draw_borders(screen)
            self.draw_grid(screen)
            screen.refresh()
            if self.life.is_changing and not self.life.is_max_generations_exceeded:
                self.life.step()
            curses.napms(200)  # пауза 200 мс
        curses.endwin()


if __name__ == "__main__":
    game = GameOfLife((20, 60), max_generations=100)
    console = Console(game)
    console.run()
