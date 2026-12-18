import curses

from life import GameOfLife
from ui import UI


class Console(UI):
    def __init__(self, life: GameOfLife, speed: int = 5) -> None:
        super().__init__(life)
        # Число поколений в секунду
        self.speed = speed

    def draw_borders(self, screen: curses.window) -> None:
        """Отобразить рамку."""
        border = "+" + "-" * self.life.cols + "+"
        screen.addstr(0, 0, border)
        for row in range(1, self.life.rows + 1):
            screen.addstr(row, 0, "|")
            screen.addstr(row, self.life.cols + 1, "|")
        screen.addstr(self.life.rows + 1, 0, border)

    def draw_grid(self, screen: curses.window) -> None:
        """Отобразить состояние клеток."""
        for row, values in enumerate(self.life.curr_generation):
            line = "".join("*" if value else " " for value in values)
            screen.addstr(row + 1, 1, line)

    def run(self) -> None:
        screen = curses.initscr()
        curses.noecho()
        curses.cbreak()
        curses.curs_set(0)
        # getch() не ждёт нажатия, а сразу возвращает -1, если клавишу не нажали
        screen.nodelay(True)
        try:
            running = True
            while running:
                screen.erase()
                self.draw_borders(screen)
                self.draw_grid(screen)
                finished = not self.life.is_changing or self.life.is_max_generations_exceeded
                status = "Game over" if finished else "Running"
                screen.addstr(
                    self.life.rows + 2,
                    0,
                    f"Generation: {self.life.generations} | {status} | press q to quit",
                )
                screen.refresh()

                key = screen.getch()
                if key in (ord("q"), ord("Q")):
                    running = False
                elif not finished:
                    self.life.step()
                curses.napms(1000 // self.speed)
        finally:
            curses.nocbreak()
            curses.echo()
            curses.endwin()


if __name__ == "__main__":
    game = GameOfLife((20, 60), max_generations=200)
    ui = Console(game)
    ui.run()
