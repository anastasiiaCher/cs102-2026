import curses

from life import GameOfLife
from ui import UI


class Console(UI):
    def __init__(self, life: GameOfLife) -> None:
        super().__init__(life)

    def draw_borders(self, screen) -> None:
        """ Отобразить рамку. """
        screen.border()

    def draw_grid(self, screen) -> None:
        """ Отобразить состояние клеток. """
        height, width = screen.getmaxyx()
        if height < 3 or width < 3:
            return

        for row_index, row in enumerate(self.life.curr_generation[: height - 2]):
            visible_cells = row[: width - 2]
            line = "".join("#" if cell == 1 else " " for cell in visible_cells)
            screen.addstr(row_index + 1, 1, line)

    def run(self) -> None:
        screen = curses.initscr()
        def game_loop(screen) -> None:
            screen.timeout(150)

            while True:
                screen.erase()
                self.draw_borders(screen)
                self.draw_grid(screen)
                screen.refresh()

                key = screen.getch()
                if key in (ord("q"), ord("Q")):
                    break

                if self.life.is_max_generations_exceeded or not self.life.is_changing:
                    break

                self.life.step()

        curses.wrapper(game_loop)
        curses.endwin()
