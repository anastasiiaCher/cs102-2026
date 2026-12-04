import random
import typing as tp

import pygame
from pygame.locals import *

Cell = tp.Tuple[int, int]
Cells = tp.List[int]
Grid = tp.List[Cells]


class GameOfLife:
    def __init__(self, width: int = 640, height: int = 480, cell_size: int = 10, speed: int = 10) -> None:
        self.width = width
        self.height = height
        self.cell_size = cell_size

        self.screen_size = width, height
        self.screen = pygame.display.set_mode(self.screen_size)

        self.cell_width = self.width // self.cell_size
        self.cell_height = self.height // self.cell_size

        self.speed = speed

        self.grid = self.create_grid()

    def draw_lines(self) -> None:
        for x in range(0, self.width, self.cell_size):
            pygame.draw.line(self.screen, pygame.Color("black"), (x, 0), (x, self.height))
        for y in range(0, self.height, self.cell_size):
            pygame.draw.line(self.screen, pygame.Color("black"), (0, y), (self.width, y))

    def run(self) -> None:
        pygame.init()
        clock = pygame.time.Clock()
        pygame.display.set_caption("Game of Life")
        self.screen.fill(pygame.Color("white"))

        self.grid = self.create_grid(randomize=True)

        running = True
        while running:
            for event in pygame.event.get():
                if event.type == QUIT:
                    running = False

            self.draw_grid()
            self.draw_lines()
            self.grid = self.get_next_generation()

            pygame.display.flip()
            clock.tick(self.speed)
        pygame.quit()

    def create_grid(self, randomize: bool = False) -> Grid:
        if randomize:
            return [[random.randint(0, 1) for _ in range(self.cell_width)] for _ in range(self.cell_height)]
        return [[0] * self.cell_width for _ in range(self.cell_height)]

    def draw_grid(self) -> None:
        for row, cells in enumerate(self.grid):
            for col, cell in enumerate(cells):
                color = pygame.Color("green") if cell else pygame.Color("white")
                x = col * self.cell_size + 1
                y = row * self.cell_size + 1
                pygame.draw.rect(self.screen, color, (x, y, self.cell_size - 1, self.cell_size - 1))

    def get_neighbours(self, cell: Cell) -> Cells:
        row, col = cell
        neighbours = []
        for r in range(row - 1, row + 2):
            for c in range(col - 1, col + 2):
                if (r, c) != (row, col) and 0 <= r < self.cell_height and 0 <= c < self.cell_width:
                    neighbours.append(self.grid[r][c])
        return neighbours

    def get_next_generation(self) -> Grid:
        new_grid = self.create_grid()
        for row in range(self.cell_height):
            for col in range(self.cell_width):
                alive = sum(self.get_neighbours((row, col)))
                if self.grid[row][col]:
                    new_grid[row][col] = int(alive in (2, 3))
                else:
                    new_grid[row][col] = int(alive == 3)
        return new_grid


if __name__ == "__main__":
    game = GameOfLife(320, 240, 20)
    game.run()
