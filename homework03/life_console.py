import curses

from life import GameOfLife
from ui import UI


class Console(UI):
    def __init__(self, life: GameOfLife) -> None:
        super().__init__(life)

    def draw_borders(self, screen) -> None:
        screen.box()

    def draw_grid(self, screen) -> None:
        for i, row in enumerate(self.life.curr_generation):
            for j, cell in enumerate(row):
                if cell == 1:
                    screen.addstr(i + 1, j + 1, "#")
                else:
                    screen.addstr(i + 1, j + 1, " ")       

    def run(self) -> None:
        screen = curses.initscr()
        curses.noecho()
        curses.cbreak()
        curses.curs_set(0)
        screen.timeout(150)

        while self.life.is_changing and not self.life.is_max_generations_exceeded:
            screen.clear()
            self.draw_borders(screen)
            self.draw_grid(screen)
            screen.refresh()

            key = screen.getch()
            if key == ord("q"):
                break

            self.life.step()
        curses.endwin()

if __name__ == "__main__":
    life = GameOfLife((18, 50), max_generations=100)
    ui = Console(life)
    ui.run()
