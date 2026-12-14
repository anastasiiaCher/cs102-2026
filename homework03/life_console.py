import curses

from life import GameOfLife
from ui import UI


class Console(UI):
    def __init__(self, life: GameOfLife) -> None:
        super().__init__(life)

    def draw_borders(self, screen) -> None:
        """Отобразить рамку."""
        screen.border()

    def draw_grid(self, screen) -> None:
        """Отобразить состояние клеток."""
        height, width = screen.getmaxyx()

        
        if height < self.life.rows + 2 or width < self.life.cols + 2:
            message = f"Size: {height}x{width}. Need: 12x17"
            screen.addnstr(0, 0, message, width - 1)
            return

    

        for row in range(self.life.rows):
            for col in range(self.life.cols):
                if self.life.curr_generation[row][col] == 1:
                    screen.addstr(row + 1, col + 1, "O")
                else:
                    screen.addstr(row + 1, col + 1, " ")
    def run(self) -> None:
        screen = curses.initscr()

        try:
            curses.curs_set(0)
            screen.nodelay(True)
            screen.keypad(True)

            while True:
                screen.clear()

                self.draw_borders(screen)
                self.draw_grid(screen)

                screen.refresh()

                key = screen.getch()

                if key in (ord("q"), ord("Q")):
                    break

                self.life.step()
                curses.napms(300)

        finally:
            curses.endwin()


if __name__ == "__main__":
    life = GameOfLife((8, 15))
    game = Console(life)
    game.run()
