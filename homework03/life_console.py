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
        height, width = screen.getmaxyx()

        for i in range(min(self.life.rows, height - 2)):
            row = self.life.curr_generation[i][: width - 2]
            line = "".join("#" if cell == 1 else " " for cell in row)
            screen.addstr(i + 1, 1, line)

    def run(self) -> None:
        screen = curses.initscr()

        try:
            curses.noecho()
            curses.cbreak()
            screen.timeout(150)

            while True:
                screen.erase()

                self.draw_borders(screen)
                self.draw_grid(screen)
                screen.refresh()

                if screen.getch() == ord("q"):
                    break

                if not self.life.is_changing:
                    break

                if self.life.is_max_generations_exceeded:
                    break

                self.life.step()

        finally:
            curses.nocbreak()
            curses.echo()
            curses.endwin()


if __name__ == "__main__":
    life = GameOfLife((24, 80), max_generations=50)
    ui = Console(life)
    ui.run()
