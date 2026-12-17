import random
import typing as tp

import pygame
from pygame.locals import *


Cell = tp.Tuple[int, int]
Cells = tp.List[int]
Grid = tp.List[tp.List[int]]


class GameOfLife:
    def __init__(
        self,
        width: int = 640,
        height: int = 480,
        cell_size: int = 10,
        speed: int = 10,
    ) -> None:
        self.width = width
        self.height = height
        self.cell_size = cell_size
        self.speed = speed

        self.cell_width = self.width // self.cell_size
        self.cell_height = self.height // self.cell_size

        pygame.init()
        self.screen_size = width, height
        self.screen = pygame.display.set_mode(self.screen_size)

        self.grid = self.create_grid(randomize=True)

    def create_grid(self, randomize: bool = False) -> Grid:
        if randomize:
            return [
                [random.randint(0, 1) for _ in range(self.cell_width)]
                for _ in range(self.cell_height)
            ]
        return [
            [0 for _ in range(self.cell_width)]
            for _ in range(self.cell_height)
        ]

    def get_neighbours(self, cell: Cell) -> Cells:
        row, col = cell
        neighbours: Cells = []

        for dr in (-1, 0, 1):
            for dc in (-1, 0, 1):
                if dr == 0 and dc == 0:
                    continue
                r, c = row + dr, col + dc
                if 0 <= r < self.cell_height and 0 <= c < self.cell_width:
                    neighbours.append(self.grid[r][c])

        return neighbours

    def get_next_generation(self) -> Grid:
        new_grid: Grid = [
            [0 for _ in range(self.cell_width)]
            for _ in range(self.cell_height)
        ]

        for r in range(self.cell_height):
            for c in range(self.cell_width):
                alive = sum(self.get_neighbours((r, c)))

                if self.grid[r][c] == 1:
                    new_grid[r][c] = 1 if alive in (2, 3) else 0
                else:
                    new_grid[r][c] = 1 if alive == 3 else 0

        return new_grid

    def draw_lines(self) -> None:
        for x in range(0, self.width, self.cell_size):
            pygame.draw.line(
                self.screen,
                pygame.Color("black"),
                (x, 0),
                (x, self.height),
            )

        for y in range(0, self.height, self.cell_size):
            pygame.draw.line(
                self.screen,
                pygame.Color("black"),
                (0, y),
                (self.width, y),
            )

    def draw_grid(self) -> None:
        for r in range(self.cell_height):
            for c in range(self.cell_width):
                color = (
                    pygame.Color("green")
                    if self.grid[r][c]
                    else pygame.Color("white")
                )
                pygame.draw.rect(
                    self.screen,
                    color,
                    (
                        c * self.cell_size,
                        r * self.cell_size,
                        self.cell_size,
                        self.cell_size,
                    ),
                )

    def run(self) -> None:
        clock = pygame.time.Clock()
        pygame.display.set_caption("Game of Life")

        running = True
        while running:
            for event in pygame.event.get():
                if event.type == QUIT:
                    running = False

            self.screen.fill(pygame.Color("white"))
            self.draw_grid()
            self.draw_lines()
            pygame.display.flip()

            self.grid = self.get_next_generation()
            clock.tick(self.speed)

        pygame.quit()


if __name__ == "__main__":
    game = GameOfLife(320, 240, 20)
    game.run()
