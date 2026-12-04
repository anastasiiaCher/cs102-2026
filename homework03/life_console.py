import curses

from life import GameOfLife
from ui import UI


class Console(UI):
    def __init__(self, life: GameOfLife) -> None:
        super().__init__(life)

    def draw_borders(self, screen) -> None:
        """ Отобразить рамку. """
        screen.border(0)

    def draw_grid(self, screen) -> None:
        """ Отобразить состояние клеток. """
        for row in range(self.life.rows):
            for col in range(self.life.cols):
                ch = "#" if self.life.curr_generation[row][col] else " "
                try:
                    screen.addch(row + 1, col + 1, ch)
                except curses.error:  # правый нижний угол экрана
                    pass

    def run(self) -> None:
        screen = curses.initscr()
        curses.curs_set(0)
        screen.timeout(100)  # ~10 кадров/с, getch не блокирует намертво
        running = True
        while running:
            key = screen.getch()
            if key in (ord("q"), ord("Q"), 27):  # q или Esc — выход
                running = False
            if self.life.is_changing and not self.life.is_max_generations_exceeded:
                self.life.step()
            screen.erase()
            self.draw_borders(screen)
            self.draw_grid(screen)
            screen.refresh()
        curses.endwin()


if __name__ == "__main__":
    Console(GameOfLife((22, 78), max_generations=100)).run()
