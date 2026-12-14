import curses

from life import GameOfLife
from ui import UI


class Console(UI):
    def __init__(self, life: GameOfLife) -> None:
        super().__init__(life)

    def draw_borders(self, screen) -> None:
        """Отобразить рамку."""
        height, width = screen.getmaxyx()
        for x in range(width - 1):
            screen.addch(0, x, "-")
            screen.addch(height - 1, x, "-")
        for y in range(height - 1):
            screen.addch(y, 0, "|")
            screen.addch(y, width - 1, "|")

    def draw_grid(self, screen) -> None:
        """Отобразить состояние клеток."""
        for row in range(self.life.rows):
            for col in range(self.life.cols):
                char = "#" if self.life.curr_generation[row][col] == 1 else "."
                y = row + 1
                x = col + 1
                screen.addch(y, x, char)
        screen.refresh()

    def run(self) -> None:
        screen = curses.initscr()
        # PUT YOUR CODE HERE
        curses.noecho()
        curses.cbreak()
        screen.keypad(True)
        curses.curs_set(0)
        screen.nodelay(True)

        try:
            while self.life.is_changing and not self.life.is_max_generations_exceeded:
                key = screen.getch()
                if key == ord("q"):
                    break
                screen.clear()
                self.draw_borders(screen)
                self.draw_grid(screen)
                screen.refresh()

                self.life.step()
                curses.napms(100)
        finally:
            curses.endwin()


if __name__ == "__main__":
    life = GameOfLife(size=(10, 40), randomize=True, max_generations=None)
    ui = Console(life)
    ui.run()
