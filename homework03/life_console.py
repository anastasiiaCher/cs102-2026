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
        # Рамка занимает по одному символу с каждой стороны
        for row, line in enumerate(self.life.curr_generation[: height - 2]):
            for col, cell in enumerate(line[: width - 2]):
                screen.addch(row + 1, col + 1, "*" if cell else " ")

    def run(self) -> None:
        screen = curses.initscr()
        curses.noecho()
        curses.cbreak()
        curses.curs_set(0)
        # Ждём нажатия клавиши не дольше 100 мс
        screen.timeout(100)

        key = -1
        while key != ord("q"):
            screen.erase()
            self.draw_borders(screen)
            self.draw_grid(screen)
            screen.refresh()

            if self.life.is_changing and not self.life.is_max_generations_exceeded:
                self.life.step()
            key = screen.getch()

        curses.endwin()


if __name__ == "__main__":
    game = GameOfLife((22, 78), max_generations=200)
    ui = Console(game)
    ui.run()
