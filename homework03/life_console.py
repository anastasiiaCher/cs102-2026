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
        for i, row in enumerate(self.life.curr_generation):
            for j, cell in enumerate(row):
                try:
                    screen.addch(i + 1, j + 1, "*" if cell else " ")
                except curses.error:
                    pass  # окно терминала меньше поля

    def run(self) -> None:
        screen = curses.initscr()
        curses.curs_set(0)
        curses.noecho()
        screen.nodelay(True)  # getch() не блокирует игру
        try:
            running = True
            while running:
                screen.clear()
                self.draw_borders(screen)
                self.draw_grid(screen)
                try:
                    screen.addstr(0, 2, " q - exit ")
                except curses.error:
                    pass
                screen.refresh()
                # Выход по клавише q
                if screen.getch() in (ord("q"), ord("Q")):
                    break
                self.life.step()
                if not self.life.is_changing or self.life.is_max_generations_exceeded:
                    running = False
                curses.napms(100)
        finally:
            curses.endwin()


if __name__ == "__main__":
    life = GameOfLife((24, 80), max_generations=50)
    Console(life).run()