import curses

from life import GameOfLife
from ui import UI


class Console(UI):
    def draw_borders(self, screen: curses.window) -> None:
        """Отобразить рамку вокруг видимой части поля."""
        screen.border()

    def draw_grid(self, screen: curses.window) -> None:
        """Вывести O для живой клетки и пробел для мертвой."""
        height, width = screen.getmaxyx()
        for row in range(min(self.life.rows, height - 2)):
            for col in range(min(self.life.cols, width - 2)):
                cell = self.life.curr_generation[row][col]
                screen.addch(row + 1, col + 1, "O" if cell else " ")

    def play(self, screen: curses.window) -> None:
        screen.timeout(150)
        while True:
            screen.erase()
            self.draw_borders(screen)
            self.draw_grid(screen)
            if screen.getmaxyx()[1] > 4:
                width = screen.getmaxyx()[1]
                screen.addnstr(0, 2, f" Generation: {self.life.generations} | Q - quit ", width - 3)
            screen.refresh()

            if screen.getch() in (ord("q"), ord("Q"), 27):
                break
            if self.life.is_max_generations_exceeded or not self.life.is_changing:
                break
            self.life.step()

    def run(self) -> None:
        # wrapper управляет настройками терминала и восстанавливает их при выходе.
        curses.wrapper(self.play)


if __name__ == "__main__":
    game = GameOfLife((20, 60), max_generations=1000)
    Console(game).run()
