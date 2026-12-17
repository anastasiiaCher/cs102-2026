import curses

from life import GameOfLife
from ui import UI


class Console(UI):
    def __init__(self, life: GameOfLife) -> None:
        super().__init__(life)

    def draw_borders(self, screen) -> None:
        """ Отобразить рамку """
        try:
            screen.border()
        except curses.error:
            pass

    def draw_grid(self, screen) -> None:
        """ Отобразить состояние клеток """
        for row in range(self.life.rows):
            for col in range(self.life.cols):
                char = "#" if self.life.curr_generation[row][col] else " "
                try:
                    screen.addch(row + 1, col + 1, char)
                except curses.error:
                    pass

    def run(self) -> None:
        screen = curses.initscr()
        curses.noecho()
        curses.cbreak()
        screen.keypad(True)
        screen.timeout(100)
        
        try:
            curses.curs_set(0)
        except curses.error:
            pass

        try:
            while True:
                screen.clear()
                self.draw_borders(screen)
                self.draw_grid(screen)
                screen.refresh()

                key = screen.getch()
                # Выход по нажатию клавиши q
                if key in (ord("q"), ord("Q")):
                    break

                if not self.life.is_changing or self.life.is_max_generations_exceeded:
                    break

                self.life.step()
        finally:
            curses.endwin()
if __name__ == "__main__":
    life = GameOfLife((20, 60), randomize=True, max_generations=50)
    Console(life).run()
