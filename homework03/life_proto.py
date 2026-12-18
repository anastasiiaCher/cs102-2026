import random
import typing as tp

import pygame
from pygame.locals import *

Cell = tp.Tuple[int, int]
Cells = tp.List[int]
Grid = tp.List[Cells]


class GameOfLife:
    def __init__(
        self, width: int = 640, height: int = 480, cell_size: int = 10, speed: int = 10
    ) -> None:
        self.width = width
        self.height = height
        self.cell_size = cell_size
        self.screen_size = width, height
        pygame.init()
        self.screen = pygame.display.set_mode(self.screen_size)
        self.cell_width = self.width // self.cell_size
        self.cell_height = self.height // self.cell_size
        self.speed = speed

    def draw_lines(self) -> None:
        for x in range(0, self.width, self.cell_size):
            pygame.draw.line(
                self.screen, pygame.Color("black"), (x, 0), (x, self.height)
            )
        for y in range(0, self.height, self.cell_size):
            pygame.draw.line(
                self.screen, pygame.Color("black"), (0, y), (self.width, y)
            )

    def run(self) -> None:
        clock = pygame.time.Clock()
        pygame.display.set_caption("Game of Life")
        self.grid = self.create_grid(randomize=True)
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == QUIT:
                    running = False

            if not running:
                break

            self.draw_grid()
            self.draw_lines()
            pygame.display.flip()
            self.grid = self.get_next_generation()
            clock.tick(self.speed)
        pygame.quit()

    def create_grid(self, randomize: bool = False) -> Grid:
        grid = []
        for i in range(self.cell_height):
            row = []
            for j in range(self.cell_width):
                if randomize:
                    row.append(random.randint(0, 1))
                else:
                    row.append(0)
            grid.append(row)
        return grid

    def draw_grid(self) -> None:
        self.screen.fill(pygame.Color("white"))
        for i in range(self.cell_height):
            for j in range(self.cell_width):
                color = "green" if self.grid[i][j] == 1 else "white"
                rect = (
                    j * self.cell_size,
                    i * self.cell_size,
                    self.cell_size,
                    self.cell_size,
                )
                pygame.draw.rect(self.screen, pygame.Color(color), rect)

    def get_neighbours(self, cell: Cell) -> Cells:
        row, col = cell
        neighbours = []
        for i in range(row - 1, row + 2):
            for j in range(col - 1, col + 2):
                if (i, j) != (row, col):
                    if 0 <= i < self.cell_height and 0 <= j < self.cell_width:
                        neighbours.append(self.grid[i][j])
        return neighbours

    def get_next_generation(self) -> Grid:
        new_grid = self.create_grid()
        for i in range(self.cell_height):
            for j in range(self.cell_width):
                count = sum(self.get_neighbours((i, j)))
                if count == 3 or (self.grid[i][j] == 1 and count == 2):
                    new_grid[i][j] = 1
        return new_grid


if __name__ == "__main__":
    game = GameOfLife()
    game.run()
