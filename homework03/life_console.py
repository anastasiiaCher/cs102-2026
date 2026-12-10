import curses

from life import GameOfLife
from ui import UI


class Console(UI):
    def __init__(self, life: GameOfLife) -> None:
        super().__init__(life)

    def draw_borders(self, screen) -> None:
        """ Отобразить рамку вокруг игрового поля. """
        bottom, right = self.life.rows + 1, self.life.cols + 1
        try:
            screen.hline(0, 1, curses.ACS_HLINE, self.life.cols)
            screen.hline(bottom, 1, curses.ACS_HLINE, self.life.cols)
            screen.vline(1, 0, curses.ACS_VLINE, self.life.rows)
            screen.vline(1, right, curses.ACS_VLINE, self.life.rows)
            screen.addch(0, 0, curses.ACS_ULCORNER)
            screen.addch(0, right, curses.ACS_URCORNER)
            screen.addch(bottom, 0, curses.ACS_LLCORNER)
            screen.addch(bottom, right, curses.ACS_LRCORNER)
        except curses.error:
            # терминал меньше игрового поля
            pass

    def draw_grid(self, screen) -> None:
        """ Отобразить состояние клеток. """
        for row, line in enumerate(self.life.curr_generation):
            for col, cell in enumerate(line):
                try:
                    screen.addch(row + 1, col + 1, "*" if cell else " ")
                except curses.error:
                    # терминал меньше игрового поля
                    pass

    def run(self) -> None:
        screen = curses.initscr()
        try:
            curses.curs_set(0)
            screen.nodelay(True)
            while True:
                screen.erase()
                self.draw_borders(screen)
                self.draw_grid(screen)
                finished = self.life.is_max_generations_exceeded or not self.life.is_changing
                status = "Игра завершена. q - выход" if finished else "q - выход"
                try:
                    screen.addstr(self.life.rows + 2, 0, f"Поколение {self.life.generations}. {status}")
                except curses.error:
                    pass
                screen.refresh()
                # завершение игры по клавише q
                if screen.getch() in (ord("q"), ord("Q")):
                    break
                if not finished:
                    self.life.step()
                curses.napms(100)
        finally:
            curses.endwin()


if __name__ == "__main__":
    Console(GameOfLife((20, 78), max_generations=500)).run()