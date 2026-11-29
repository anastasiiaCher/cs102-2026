import pathlib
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
        size: tp.Tuple[int, int],
        randomize: bool = True,
        max_generations: tp.Optional[float] = float("inf"),
    ) -> None:
        # Размер клеточного поля
        self.rows, self.cols = size
        # Предыдущее поколение клеток
        self.prev_generation = self.create_grid()
        # Текущее поколение клеток
        self.curr_generation = self.create_grid(randomize=randomize)
        # Максимальное число поколений
        self.max_generations = max_generations
        # Текущее число поколений
        self.generations = 1

    def create_grid(self, randomize: bool = False) -> Grid:
        if randomize:
            return [
                [random.randint(0, 1) for _ in range(self.cols)]
                for _ in range(self.rows)
            ]

        return [
            [0 for _ in range(self.cols)]
            for _ in range(self.rows)
        ]

    def get_neighbours(self, cell: Cell) -> Cells:
        row, col = cell
        neighbours = []
        for i in range(3):
            for j in range(3):
                a = row - 1 + i
                b = col - 1 + j
                if not (i == 1 and j == 1) \
                        and 0 <= a < self.rows \
                        and 0 <= b < self.cols:
                    neighbours.append(self.curr_generation[a][b])
        return neighbours

    def get_next_generation(self) -> Grid:
        newgrid = [
            [0 for _ in range(self.cols)]
            for _ in range(self.rows)
        ]
        for row in range(self.rows):
            for col in range(self.cols):
                alive = sum(self.get_neighbours((row, col)))
                if self.curr_generation[row][col] == 1:
                    if alive in (2,3):
                        newgrid[row][col] = 1
                else:
                    if alive == 3:
                        newgrid[row][col] = 1
        return newgrid

    def step(self) -> None:
        self.prev_generation = self.curr_generation
        self.curr_generation = self.get_next_generation()
        self.generations += 1

    @property
    def is_max_generations_exceeded(self) -> bool:
        return self.generations >= self.max_generations

    @property
    def is_changing(self) -> bool:
        return self.prev_generation != self.curr_generation

    @staticmethod
    def from_file(filename: pathlib.Path) -> "GameOfLife":
        with open(filename, "r") as f:
            grid = [
                [int(v) for v in line.strip()]
                for line in f
                if line.strip()
            ]

        rows = len(grid)
        cols = len(grid[0]) if rows else 0

        game = GameOfLife((rows, cols), randomize=False)
        game.curr_generation = grid
        return game

    def save(self, filename: pathlib.Path) -> None:
        with open(filename, "w") as f:
            for row in self.curr_generation:
                f.write("".join(str(v) for v in row) + "\n")
