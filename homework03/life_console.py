import curses

from life import GameOfLife
from ui import UI


class Console(UI):
    def draw_borders(self, screen: curses.window) -> None:
        """Нарисовать рамку терминала с помощью curses."""
        height, width = screen.getmaxyx()
        if height >= 2 and width >= 2:
            screen.border()

    def draw_grid(self, screen: curses.window) -> None:
        """Нарисовать видимую часть поля внутри рамки."""
        height, width = screen.getmaxyx()
        visible_rows = max(0, height - 2)
        visible_cols = max(0, width - 2)
        for row, values in enumerate(self.life.curr_generation[:visible_rows], start=1):
            for col, alive in enumerate(values[:visible_cols], start=1):
                if alive:
                    screen.addch(row, col, "#")

    def run(self) -> None:
        curses.wrapper(self._run)

    def _run(self, screen: curses.window) -> None:
        screen.timeout(100)
        while True:
            screen.erase()
            self.draw_borders(screen)
            self.draw_grid(screen)
            _, width = screen.getmaxyx()
            if width > 2:
                if self.life.is_max_generations_exceeded:
                    title = " Game over: generation limit reached | q: quit "
                elif not self.life.is_changing:
                    title = " Game over: stable field | q: quit "
                else:
                    title = f" Generation {self.life.generations} | q: quit "

                screen.addnstr(0, 1, title, width - 2)
            screen.refresh()

            if screen.getch() in (ord("q"), ord("Q")):
                return
            if self.life.is_changing and not self.life.is_max_generations_exceeded:
                self.life.step()


if __name__ == "__main__":
    Console(GameOfLife((22, 78), max_generations=50)).run()
