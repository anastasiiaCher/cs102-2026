import curses

from life import GameOfLife
from ui import UI


class Console(UI):
    def __init__(self, life: GameOfLife) -> None:
        super().__init__(life)

    @staticmethod
    def put(screen, y: int, x: int, text: str) -> None:
        max_y, max_x = screen.getmaxyx()
        if 0 <= y < max_y and 0 <= x < max_x:
            try:
                screen.addstr(y, x, text[: max_x - x])
            except curses.error:
                pass

    def draw_borders(self, screen) -> None:
        height = self.life.rows + 2
        width = self.life.cols + 2
        horizontal = "+" + "-" * (width - 2) + "+"
        self.put(screen, 0, 0, horizontal)
        self.put(screen, height - 1, 0, horizontal)
        for y in range(1, height - 1):
            self.put(screen, y, 0, "|")
            self.put(screen, y, width - 1, "|")

    def draw_grid(self, screen) -> None:
        for y, row in enumerate(self.life.curr_generation):
            self.put(screen, y + 1, 1, "".join("*" if cell else " " for cell in row))

    def run(self) -> None:
        screen = curses.initscr()
        try:
            curses.noecho()
            try:
                curses.curs_set(0)
            except curses.error:
                pass
            screen.timeout(100)
            while True:
                screen.erase()
                self.draw_borders(screen)
                self.draw_grid(screen)
                self.put(screen, self.life.rows + 2, 0, "Press q to quit")
                screen.refresh()
                if screen.getch() == ord("q"):
                    break
                if not self.life.is_changing or self.life.is_max_generations_exceeded:
                    self.put(screen, self.life.rows + 3, 0, "Game over. Press any key.")
                    screen.refresh()
                    screen.timeout(-1)
                    screen.getch()
                    break
                self.life.step()
        finally:
            curses.endwin()


if __name__ == "__main__":
    life = GameOfLife((24, 80), max_generations=50)
    ui = Console(life)
    ui.run()
