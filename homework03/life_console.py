import curses
import pathlib

from life import GameOfLife
from ui import UI


class Console(UI):
    """Консольный интерфейс.

    Клавиши: пробел — пауза, стрелки — курсор (на паузе), Enter/x — инвертировать
    клетку (на паузе), s — сохранить в life_save.txt, q — выход.
    """

    SAVE_FILE = pathlib.Path("life_save.txt")

    def __init__(self, life: GameOfLife) -> None:
        super().__init__(life)

    def draw_borders(self, screen) -> None:
        """Отобразить рамку."""
        screen.border()

    def draw_grid(self, screen) -> None:
        """Отобразить состояние клеток."""
        for i, row in enumerate(self.life.curr_generation):
            for j, value in enumerate(row):
                try:
                    screen.addch(i + 1, j + 1, "*" if value else " ")
                except curses.error:
                    pass  # поле больше окна терминала

    def run(self) -> None:
        screen = curses.initscr()
        try:
            curses.noecho()
            curses.cbreak()
            curses.curs_set(0)
            screen.keypad(True)
            screen.timeout(100)  # getch() не блокирует игру надолго

            paused = False
            row = col = 0
            while True:
                screen.erase()
                self.draw_borders(screen)
                self.draw_grid(screen)
                if paused:
                    try:
                        screen.chgat(row + 1, col + 1, 1, curses.A_REVERSE)
                        screen.addstr(self.life.rows + 1, 2, " PAUSE ")
                    except curses.error:
                        pass
                screen.refresh()

                key = screen.getch()
                if key in (ord("q"), ord("Q")):
                    break
                if key == ord(" "):
                    paused = not paused
                elif key in (ord("s"), ord("S")):
                    self.life.save(self.SAVE_FILE)
                elif paused:
                    if key == curses.KEY_UP:
                        row = (row - 1) % self.life.rows
                    elif key == curses.KEY_DOWN:
                        row = (row + 1) % self.life.rows
                    elif key == curses.KEY_LEFT:
                        col = (col - 1) % self.life.cols
                    elif key == curses.KEY_RIGHT:
                        col = (col + 1) % self.life.cols
                    elif key in (10, 13, curses.KEY_ENTER, ord("x")):
                        self.life.toggle_cell(row, col)

                if not paused:
                    self.life.step()
                    if (
                        self.life.is_max_generations_exceeded
                        or not self.life.is_changing
                    ):
                        break
        finally:
            curses.curs_set(1)
            curses.nocbreak()
            screen.keypad(False)
            curses.echo()
            curses.endwin()


if __name__ == "__main__":
    life = GameOfLife((24, 80), max_generations=500)
    Console(life).run()
