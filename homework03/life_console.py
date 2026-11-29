import curses

from life import GameOfLife
from ui import UI


class Console(UI):
    def __init__(self, life: GameOfLife) -> None:
        super().__init__(life)

    def draw_borders(self, screen) -> None:

        """Отобразить рамку."""
        screen.addstr(0, 0, "-" * (self.life.cols + 2))
        screen.addstr(self.life.rows + 1, 0, "-" * (self.life.cols + 2))
        for i in range(self.life.rows):
            screen.addstr(i + 1, 0, "|")
            screen.addstr(i + 1, self.life.cols + 1, "|")

    def draw_grid(self, screen) -> None:
        """Отобразить состояние клеток."""
        for i in range(self.life.rows):
            for j in range(self.life.cols):
                cell = self.life.curr_generation[i][j]
                if cell == 1:
                    symbol = "*"  # alive
                else:
                    symbol = "."  # dead
                screen.addstr(i + 1, j + 1, symbol)

    def run(self) -> None:
        screen = curses.initscr()
        screen.nodelay(True)
        while self.life.is_changing and not self.life.is_max_generations_exceeded:
            screen.clear()
            self.draw_borders(screen)
            self.draw_grid(screen)
            screen.refresh()
            curses.napms(300)
            self.life.step()
            if screen.getch() != -1:
                break
        curses.endwin()


if __name__ == "__main__":
    life = GameOfLife((5, 5))
    console = Console(life)
    console.run()
=======
        """ Отобразить рамку. """
        pass

    def draw_grid(self, screen) -> None:
        """ Отобразить состояние клеток. """
        pass

    def run(self) -> None:
        screen = curses.initscr()
        # PUT YOUR CODE HERE
        curses.endwin()

