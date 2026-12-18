import curses

from life import GameOfLife
from ui import UI


class Console(UI):
    def __init__(self, life: GameOfLife) -> None:
        super().__init__(life)

    def draw_borders(self, screen) -> None:
        screen.border()

    def draw_grid(self, screen) -> None:
        height, width = screen.getmaxyx()
        for i in range(min(self.life.rows, height - 2)):
            for j in range(min(self.life.cols, width - 2)):
                char = "#" if self.life.curr_generation[i][j] == 1 else " "
                screen.addch(i + 1, j + 1, char)

    def run(self) -> None:
        screen = curses.initscr()
        curses.noecho()
        curses.cbreak()
        try:
            height, width = screen.getmaxyx()
            screen = curses.newwin(
                min(self.life.rows + 2, height), min(self.life.cols + 2, width), 0, 0
            )
            screen.timeout(200)
            while True:
                screen.erase()
                self.draw_borders(screen)
                self.draw_grid(screen)
                screen.refresh()

                key = screen.getch()
                if key == ord("q"):
                    break
                if not self.life.is_changing or self.life.is_max_generations_exceeded:
                    break
                self.life.step()
        finally:
            curses.nocbreak()
            curses.echo()
            curses.endwin()


if __name__ == "__main__":
    life = GameOfLife((12, 30))
    Console(life).run()
