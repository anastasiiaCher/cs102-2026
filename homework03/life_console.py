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

        for row in range(min(self.life.rows, height - 2)):
            for col in range(min(self.life.cols, width - 2)):
                cell = self.life.curr_generation[row][col]
                symbol = "#" if cell else " "
                screen.addch(row + 1, col + 1, symbol)

    def run(self) -> None:
        curses.wrapper(self._run)

    def _run(self, screen) -> None:
        curses.curs_set(0)
        screen.timeout(150)

        while True:
            screen.erase()

            self.draw_borders(screen)
            self.draw_grid(screen)

            height, width = screen.getmaxyx()

            status = (
                f" Generation: {self.life.generations} | Q - Exit "
            )

            screen.addnstr(0, 2, status, max(0, width - 4))
            screen.refresh()

            key = screen.getch()

            if key in (ord("q"), ord("Q")):
                break

            if (
                self.life.is_changing
                and not self.life.is_max_generations_exceeded
            ):
                self.life.step()


if __name__ == "__main__":
    life = GameOfLife((20, 70), max_generations=100)
    ui = Console(life)
    ui.run()
