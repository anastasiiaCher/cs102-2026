import curses
from life import GameOfLife
from ui import UI

class Console(UI):
    def __init__(self, life: GameOfLife) -> None:
        super().__init__(life)

    def draw_borders(self, screen) -> None:
        screen.border(0)

    def draw_grid(self, screen) -> None:
        max_y, max_x = screen.getmaxyx()
        for r in range(self.life.rows):
            for c in range(self.life.cols):
                if r + 1 < max_y - 1 and c + 1 < max_x - 1:
                    if self.life.curr_generation[r][c] == 1:
                        symbol = "*"
                    else:
                        symbol = " "
                    screen.addstr(r + 1, c + 1, symbol)

    def run(self) -> None:
        screen = curses.initscr()
        curses.noecho()
        curses.curs_set(0)
        screen.nodelay(1)

        running = True
        while running:
            screen.clear()
            self.draw_borders(screen)
            self.draw_grid(screen)
            screen.refresh()

            key = screen.getch()
            if key == ord("q"):
                running = False
            
            self.life.step()
            curses.napms(100)

        curses.endwin()

