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
        # Copy from previous assignment
        grid = []

        for _ in range(self.rows):
            row = []
            for _ in range(self.cols):
                if randomize:
                    row.append(random.randint(0, 1))
                else:
                    row.append(0)
            grid.append(row)

        return grid

    def get_neighbours(self, cell: Cell) -> Cells:
        # Copy from previous assignment
        row, col = cell
        neighbours = []

        for row_shift in (-1, 0, 1):
            for col_shift in (-1, 0, 1):
                if row_shift == 0 and col_shift == 0:
                    continue

                neighbour_row = row + row_shift
                neighbour_col = col + col_shift

                if 0 <= neighbour_row < self.rows and 0 <= neighbour_col < self.cols:
                    neighbours.append(
                        self.curr_generation[neighbour_row][neighbour_col]
                    )

        return neighbours

    def get_next_generation(self) -> Grid:
        # Copy from previous assignment
        next_grid = self.create_grid()

        for row in range(self.rows):
            for col in range(self.cols):
                neighbours = self.get_neighbours((row, col))
                alive_neighbours = sum(neighbours)

                if self.curr_generation[row][col] == 1:
                    if alive_neighbours in (2, 3):
                        next_grid[row][col] = 1
                else:
                    if alive_neighbours == 3:
                        next_grid[row][col] = 1

        return next_grid

    def step(self) -> None:
        """
        Выполнить один шаг игры.
        """
        self.prev_generation = [row.copy() for row in self.curr_generation]
        self.curr_generation = self.get_next_generation()
        self.generations += 1

    @property
    def is_max_generations_exceeded(self) -> bool:
        """
        Проверка превышения максимального числа поколений.
        """
        if self.max_generations is None:
            return False

        return self.generations >= self.max_generations

    @property
    def is_changing(self) -> bool:
        """
        Изменилось ли состояние клеток с предыдущего шага.
        """
        return self.prev_generation != self.curr_generation

    @staticmethod
    def from_file(filename: pathlib.Path) -> "GameOfLife":
        """
        Прочитать состояние клеток из указанного файла.
        """
        with open(filename, "r", encoding="utf-8") as file:
            grid = [
                [int(cell) for cell in line.strip()] for line in file if line.strip()
            ]

        game = GameOfLife(
            size=(len(grid), len(grid[0])),
            randomize=False,
        )
        game.curr_generation = grid

        return game

    def save(self, filename: pathlib.Path) -> None:
        """
        Сохранить текущее состояние клеток в указанный файл.
        """
        with open(filename, "w", encoding="utf-8") as file:
            for row in self.curr_generation:
                file.write("".join(str(cell) for cell in row) + "\n")
