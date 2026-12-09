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
        for row in range(self.life.rows):
            for col in range(self.life.cols):
                cell = self.life.curr_generation[row][col]
                cell1 = " " if cell == 0 else "#"
                screen.addch(row + 1, col + 1, cell1)

    def run(self) -> None:
        screen = curses.initscr()
        screen.timeout(150)
        while True:
            self.draw_borders(screen)
            self.draw_grid(screen)
            screen.refresh()
            if screen.getch() == ord("q"):
                break
            if self.life.is_max_generations_exceeded or not self.life.is_changing:
                break
            self.life.step()
        curses.endwin()
