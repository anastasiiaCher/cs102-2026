import curses

from life import GameOfLife
from ui import UI


class Console(UI):
    def __init__(self, life: GameOfLife) -> None:
        super().__init__(life)

    def draw_borders(self, screen) -> None:
        """Отобразить рамку."""
        height = self.life.rows + 2
        width = self.life.cols + 2
        for y in range(height):
            screen.addch(y, 0, "#")
            screen.addch(y, width - 1, "#")
        for x in range(width):
            screen.addch(0, x, "#")
            screen.addch(height - 1, x, "#")

    def draw_grid(self, screen) -> None:
        """Отобразить состояние клеток."""
        for row in range(self.life.rows):
            for col in range(self.life.cols):
                cell_val = self.life.curr_generation[row][col]
                char = "*" if cell_val == 1 else " "
                screen.addch(row + 1, col + 1, char)

    def run(self) -> None:
        screen = curses.initscr()
        try:
            curses.noecho()
            curses.cbreak()
            screen.keypad(True)
            curses.curs_set(0)
            screen.timeout(100)

            while self.life.is_changing and not self.life.is_max_generations_exceeded:
                screen.erase()
                self.draw_borders(screen)
                self.draw_grid(screen)
                screen.addstr(
                    self.life.rows + 2, 0, f"Generation: {self.life.generations}"
                )
                screen.refresh()
                self.life.step()
                key = screen.getch()
                if key == ord("q"):
                    break
        finally:
            curses.endwin()


if __name__ == "__main__":
    life = GameOfLife(size=(20, 40), randomize=True, max_generations=100)
    ui = Console(life)
    ui.run()
