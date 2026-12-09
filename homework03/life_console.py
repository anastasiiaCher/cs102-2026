import curses

from life import GameOfLife
from ui import UI


class Console(UI):
    def __init__(self, life: GameOfLife) -> None:
        super().__init__(life)

    def draw_borders(self, screen) -> None:
        """Отобразить рамку."""
        screen.border("|", "|", "-", "-", "+", "+", "+", "+")

    def draw_grid(self, screen) -> None:
        """Отобразить состояние клеток."""
        for row in range(self.life.rows):
            for col in range(self.life.cols):
                if self.life.curr_generation[row][col] == 1:
                    screen.addch(row + 1, col + 1, "*")
                else:
                    screen.addch(row + 1, col + 1, " ")

    def run(self) -> None:
        screen = curses.initscr()
        curses.noecho()
        curses.curs_set(0)
        window = curses.newwin(self.life.rows + 2, self.life.cols + 2, 0, 0)
        window.nodelay(True)
        try:
            while True:
                window.clear()
                self.draw_borders(window)
                self.draw_grid(window)
                window.refresh()
                if window.getch() == ord("q"):
                    break
                if self.life.is_changing and not self.life.is_max_generations_exceeded:
                    self.life.step()
                curses.napms(100)
        finally:
            curses.endwin()


if __name__ == "__main__":
    game = GameOfLife((20, 60), max_generations=200)
    ui = Console(game)
    ui.run()
