import curses

from life import GameOfLife
from ui import UI


class Console(UI):
    def __init__(self, life: GameOfLife) -> None:
        super().__init__(life)

    def draw_borders(self, screen) -> None:
        """ Отобразить рамку. """
        line = "+" + "-" * self.life.cols + "+"
        screen.addstr(0, 0, line)
        screen.addstr(self.life.rows + 1, 0, line)
        for i in range(1, self.life.rows + 1):
            screen.addstr(i, 0, "|")
            screen.addstr(i, self.life.cols + 1, "|")

    def draw_grid(self, screen) -> None:
        """ Отобразить состояние клеток. """
        for i in range(self.life.rows):
            for j in range(self.life.cols):
                if self.life.curr_generation[i][j] == 1:
                    screen.addstr(i + 1, j + 1, "*")
                else:
                    screen.addstr(i + 1, j + 1, " ")

    def run(self) -> None:
        screen = curses.initscr()
        curses.noecho()
        curses.curs_set(0)
        screen.nodelay(True)

        while True:
            screen.erase()
            self.draw_borders(screen)
            self.draw_grid(screen)
            screen.refresh()

            key = screen.getch()
            if key == ord("q"):
                break

            if self.life.is_changing and not self.life.is_max_generations_exceeded:
                self.life.step()

            curses.napms(200)
        curses.endwin()



if __name__ == "__main__":
    life = GameOfLife((20, 50), max_generations=50)
    ui = Console(life)
    ui.run()