import random
import typing as tp

import pygame
from pygame.locals import *

Cell = tp.Tuple[int, int]
Cells = tp.List[int]
Grid = tp.List[Cells]


class GameOfLife:
    def __init__(
        self,
        width: int = 640,
        height: int = 480,
        cell_size: int = 10,
        speed: int = 10,
    ) -> None:
        pygame.init()

        self.width = width
        self.height = height
        self.cell_size = cell_size

        self.screen_size = width, height
        self.screen = pygame.display.set_mode(self.screen_size)

        self.cell_width = self.width // self.cell_size
        self.cell_height = self.height // self.cell_size

        self.speed = speed

    def draw_lines(self) -> None:
        """Отрисовать сетку."""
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

    def run(self) -> None:
        """Запустить игру."""
        pygame.init()
        clock = pygame.time.Clock()
        pygame.display.set_caption("Game of Life")

        self.grid = self.create_grid(randomize=True)

        running = True
        while running:
            for event in pygame.event.get():
                if event.type == QUIT:
                    running = False

            self.screen.fill(pygame.Color("white"))
            self.draw_grid()
            self.draw_lines()

            self.grid = self.get_next_generation()

            pygame.display.flip()
            clock.tick(self.speed)

        pygame.quit()

    def create_grid(self, randomize: bool = False) -> Grid:
        """Создание списка клеток."""
        grid = []

        for _ in range(self.cell_height):
            row = []
            for _ in range(self.cell_width):
                if randomize:
                    row.append(random.randint(0, 1))
                else:
                    row.append(0)
            grid.append(row)

        return grid

    def draw_grid(self) -> None:
        """Отрисовка списка клеток."""
        for y in range(self.cell_height):
            for x in range(self.cell_width):
                if self.grid[y][x] == 1:
                    color = pygame.Color("green")
                else:
                    color = pygame.Color("white")

                pygame.draw.rect(
                    self.screen,
                    color,
                    (
                        x * self.cell_size,
                        y * self.cell_size,
                        self.cell_size,
                        self.cell_size,
                    ),
                )

    def get_neighbours(self, cell: Cell) -> Cells:
        """Вернуть список соседних клеток."""
        row, col = cell
        neighbours = []

        for i in range(row - 1, row + 2):
            for j in range(col - 1, col + 2):
                if (i, j) == cell:
                    continue

                if 0 <= i < self.cell_height and 0 <= j < self.cell_width:
                    neighbours.append(self.grid[i][j])

        return neighbours

    def get_next_generation(self) -> Grid:
        """Получить следующее поколение клеток."""
        new_grid = []

        for i in range(self.cell_height):
            row = []

            for j in range(self.cell_width):
                neighbours = self.get_neighbours((i, j))
                alive = sum(neighbours)

                if self.grid[i][j] == 1:
                    if alive == 2 or alive == 3:
                        row.append(1)
                    else:
                        row.append(0)
                else:
                    if alive == 3:
                        row.append(1)
                    else:
                        row.append(0)

            new_grid.append(row)

        return new_grid


if __name__ == "__main__":
    game = GameOfLife(320, 240, 20)
    game.run()
