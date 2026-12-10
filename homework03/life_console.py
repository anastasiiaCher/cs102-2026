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
                if self.life.curr_generation[row][col] == 1:
                    screen.addch(row + 1, col + 1, "O")
                else:
                    screen.addch(row + 1, col + 1, " ")

    def run(self) -> None:
        screen = curses.initscr()
        try:
            curses.noecho()
            curses.cbreak()
            screen.keypad(True)
            screen.timeout(200)

            while True:
                screen.clear()

                self.draw_borders(screen)
                self.draw_grid(screen)

                screen.addstr(0, 2, f" Generation: {self.life.generations} ")

                screen.refresh()

                key = screen.getch()

                # Выход по клавише Q
                if key in (ord("q"), ord("Q")):
                    break

                # Проверка завершения игры
                if self.life.is_max_generations_exceeded or not self.life.is_changing:
                    break

                self.life.step()

        finally:
            screen.keypad(False)
            curses.nocbreak()
            curses.echo()
            curses.endwin()


if __name__ == "__main__":
    life = GameOfLife((20, 40), max_generations=1000)
    console = Console(life)
    console.run()
