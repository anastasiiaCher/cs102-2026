import curses

from life import GameOfLife
from ui import UI


class Console(UI):
    def __init__(self, life: GameOfLife) -> None:
        super().__init__(life)

    def draw_borders(self, screen) -> None:
        """отобразить рамку"""
        screen.border()

    def draw_grid(self, screen) -> None:
        """отобразить состояние клеток"""
        for i, row in enumerate(self.life.curr_generation):
            for j, cell in enumerate(row):
                screen.addch(i + 1, j + 1, "*" if cell else " ")

    def run(self) -> None:
        screen = curses.initscr()
        curses.curs_set(0)
        win = curses.newwin(self.life.rows + 2, self.life.cols + 2)
        win.nodelay(True)
        try:
            running = True
            while running and not self.life.is_max_generations_exceeded and self.life.is_changing:
                if win.getch() == ord("q"):
                    running = False
                win.clear()
                self.draw_borders(win)
                self.draw_grid(win)
                win.refresh()
                self.life.step()
                curses.napms(100)
        finally:
            curses.endwin()


if __name__ == "__main__":
    life = GameOfLife((24, 80))
    console = Console(life)
    console.run()
