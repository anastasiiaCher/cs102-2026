import curses

from life import GameOfLife
from ui import UI


class Console(UI):
    def __init__(self, life: GameOfLife) -> None:
        super().__init__(life)

    def draw_borders(self, screen) -> None:
        """Отобразить рамку."""
        screen.box()

    def draw_grid(self, screen) -> None:
        """Отобразить состояние клеток."""
        for i, row in enumerate(self.life.curr_generation):
            for j, cell in enumerate(row):
                screen.addch(i + 1, j + 1, "*" if cell else " ")

    def run(self) -> None:
        screen = curses.initscr()
        try:
            max_y, max_x = screen.getmaxyx()
            if self.life.rows + 2 > max_y or self.life.cols + 2 > max_x:
                raise ValueError(
                    f"Поле {self.life.rows}x{self.life.cols} не помещается "
                    f"в терминал {max_y}x{max_x}"
                )
            curses.noecho()
            curses.cbreak()
            curses.curs_set(0)
            win = curses.newwin(self.life.rows + 2, self.life.cols + 2, 0, 0)
            win.timeout(100)
            paused = False
            running = True
            while running:
                win.erase()
                self.draw_borders(win)
                self.draw_grid(win)
                win.refresh()
                key = win.getch()
                if key == ord("q"):
                    running = False
                elif key == ord(" "):
                    paused = not paused
                if not paused:
                    self.life.step()
                    if (
                        self.life.is_max_generations_exceeded
                        or not self.life.is_changing
                    ):
                        win.timeout(-1)
                        win.getch()
                        running = False
        finally:
            curses.endwin()
