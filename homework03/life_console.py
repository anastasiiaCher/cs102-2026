import curses

from life import GameOfLife
from ui import UI


class Console(UI):
    def draw_borders(self, screen: curses.window) -> None:
        """Нарисовать рамку вокруг видимой части поля."""
        height, width = screen.getmaxyx()
        bottom = min(self.life.rows + 1, height - 2)
        right = min(self.life.cols + 1, width - 1)
        if bottom < 1 or right < 1:
            return

        screen.addstr(0, 0, "+" + "-" * (right - 1) + "+")
        for row in range(1, bottom):
            screen.addch(row, 0, "|")
            screen.addch(row, right, "|")
        screen.addstr(bottom, 0, "+" + "-" * (right - 1) + "+")

    def draw_grid(self, screen: curses.window) -> None:
        """Вывести живые клетки внутри рамки."""
        height, width = screen.getmaxyx()
        if height < 4 or width < 3:
            return
        for row, cells in enumerate(self.life.curr_generation[: height - 3], start=1):
            text = "".join("O" if alive else " " for alive in cells[: width - 2])
            screen.addstr(row, 1, text)

    def run(self) -> None:
        curses.wrapper(self._run)

    def _run(self, screen: curses.window) -> None:
        screen.timeout(150)
        while True:
            screen.erase()
            self.draw_borders(screen)
            self.draw_grid(screen)
            height, width = screen.getmaxyx()
            status = f"Generation {self.life.generations} | Q: quit"
            if width > 1:
                screen.addnstr(height - 1, 0, status, width - 1)
            screen.refresh()

            if screen.getch() in (ord("q"), ord("Q")):
                return
            if self.life.is_max_generations_exceeded or not self.life.is_changing:
                return
            self.life.step()


if __name__ == "__main__":
    Console(GameOfLife((20, 60), max_generations=50)).run()
