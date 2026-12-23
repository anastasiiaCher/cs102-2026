import random
import pathlib
import abc
import curses
import pygame
from pygame.locals import *
from typing import List, Tuple, Optional

Cell = Tuple[int, int]
Cells = List[Cell]
Grid = List[List[int]]


class GameOfLife:

    def __init__(self, size: Tuple[int, int], randomize: bool = True,
                 max_generations: Optional[int] = None) -> None:
        self.rows, self.cols = size
        self.prev_generation = self.create_grid()
        self.curr_generation = self.create_grid(randomize=randomize)
        self.max_generations = max_generations
        self.generations = 1

    def create_grid(self, randomize: bool = False) -> Grid:
        if randomize:
            return [[random.randint(0, 1) for _ in range(self.cols)]
                    for _ in range(self.rows)]
        return [[0 for _ in range(self.cols)] for _ in range(self.rows)]

    def get_neighbours(self, cell: Cell) -> Cells:
        r, c = cell
        result = []
        for dr in (-1, 0, 1):
            for dc in (-1, 0, 1):
                if dr == 0 and dc == 0:
                    continue
                nr, nc = r + dr, c + dc
                if 0 <= nr < self.rows and 0 <= nc < self.cols:
                    result.append((nr, nc))
        return result

    def get_next_generation(self) -> Grid:
        new = [[0] * self.cols for _ in range(self.rows)]
        for r in range(self.rows):
            for c in range(self.cols):
                alive = sum(self.curr_generation[nr][nc]
                            for nr, nc in self.get_neighbours((r, c)))
                if self.curr_generation[r][c] == 1:
                    new[r][c] = 1 if alive in (2, 3) else 0
                else:
                    new[r][c] = 1 if alive == 3 else 0
        return new

    def step(self) -> None:
        self.prev_generation = self.curr_generation
        self.curr_generation = self.get_next_generation()
        self.generations += 1

    @property
    def is_max_generations_exceeded(self) -> bool:
        return (self.max_generations is not None
                and self.generations >= self.max_generations)

    @property
    def is_changing(self) -> bool:
        return self.curr_generation != self.prev_generation

    @staticmethod
    def from_file(filename: pathlib.Path) -> 'GameOfLife':
        with open(filename) as f:
            lines = [line.strip() for line in f if line.strip()]
        grid = [[int(ch) for ch in line] for line in lines]
        life = GameOfLife((len(grid), len(grid[0])), randomize=False)
        life.curr_generation = grid
        life.prev_generation = [row[:] for row in grid]
        return life

    def save(self, filename: pathlib.Path) -> None:
        with open(filename, 'w') as f:
            for row in self.curr_generation:
                f.write(''.join(str(x) for x in row) + '\n')


class UI(abc.ABC):
    def __init__(self, life: GameOfLife) -> None:
        self.life = life

    @abc.abstractmethod
    def run(self) -> None:
        pass


class Console(UI):

    def __init__(self, life: GameOfLife) -> None:
        super().__init__(life)

    def draw_borders(self, screen) -> None:
        screen.border('|', '|', '-', '-', '+', '+', '+', '+')

    def draw_grid(self, screen) -> None:
        for r in range(self.life.rows):
            for c in range(self.life.cols):
                ch = '#' if self.life.curr_generation[r][c] else ' '
                try:
                    screen.addstr(r + 1, c + 1, ch)
                except curses.error:
                    pass

    def run(self) -> None:
        screen = curses.initscr()
        curses.curs_set(0)
        screen.nodelay(True)
        screen.timeout(100)
        try:
            while self.life.is_changing and not self.life.is_max_generations_exceeded:
                self.life.step()
                screen.erase()
                self.draw_borders(screen)
                self.draw_grid(screen)
                screen.refresh()
                key = screen.getch()
                if key == ord('q'):
                    break
        finally:
            curses.endwin()


class GUI(UI):

    def __init__(self, life: GameOfLife, cell_size: int = 10,
                 speed: int = 10) -> None:
        super().__init__(life)
        self.cell_size = cell_size
        self.speed = speed
        self.width = self.life.cols * cell_size
        self.height = self.life.rows * cell_size
        self.screen = pygame.display.set_mode((self.width, self.height))
        self.paused = False

    def draw_lines(self) -> None:
        for x in range(0, self.width, self.cell_size):
            pygame.draw.line(self.screen, pygame.Color('black'),
                             (x, 0), (x, self.height))
        for y in range(0, self.height, self.cell_size):
            pygame.draw.line(self.screen, pygame.Color('black'),
                             (0, y), (self.width, y))

    def draw_grid(self) -> None:
        for r in range(self.life.rows):
            for c in range(self.life.cols):
                color = (pygame.Color('green')
                         if self.life.curr_generation[r][c]
                         else pygame.Color('white'))
                pygame.draw.rect(self.screen, color,
                                 (c * self.cell_size, r * self.cell_size,
                                  self.cell_size, self.cell_size))

    def run(self) -> None:
        pygame.init()
        clock = pygame.time.Clock()
        pygame.display.set_caption('Game of Life')
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == QUIT:
                    running = False
                elif event.type == KEYDOWN:
                    if event.key == K_SPACE:
                        self.paused = not self.paused
                    elif event.key == K_ESCAPE:
                        running = False
                elif event.type == MOUSEBUTTONDOWN and self.paused:
                    mx, my = event.pos
                    c = mx // self.cell_size
                    r = my // self.cell_size
                    if 0 <= r < self.life.rows and 0 <= c < self.life.cols:
                        self.life.curr_generation[r][c] ^= 1

            if not self.paused:
                if self.life.is_changing and not self.life.is_max_generations_exceeded:
                    self.life.step()

            self.screen.fill(pygame.Color('white'))
            self.draw_grid()
            self.draw_lines()
            pygame.display.flip()
            clock.tick(self.speed)
        pygame.quit()


if __name__ == '__main__':
    life = GameOfLife((24, 80), randomize=True, max_generations=50)
    ui = Console(life)

if __name__ == '__main__':
    life = GameOfLife((24, 80), randomize=True, max_generations=50)
    ui = Console(life)

if __name__ == '__main__':
    life = GameOfLife((20, 30), randomize=True, max_generations=200)
    ui = GUI(life, cell_size=20, speed=5)
    ui.run()
