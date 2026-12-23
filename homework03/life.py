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
        return [[random.randint(0, 1) if randomize else 0 for j in range(self.cols)] for i in range(self.rows)]

    def get_neighbours(self, cell: Cell) -> Cells:
        # Copy from previous assignment
        row, col = cell

        return [
            self.curr_generation[i][j]
            for i in range(row - 1, row + 2)
            for j in range(col - 1, col + 2)
            if 0 <= i < self.rows and 0 <= j < self.cols and (i, j) != cell
        ]

    def get_next_generation(self) -> Grid:
        # Copy from previous assignment
        return [
            [
                int(
                    sum(self.get_neighbours((i, j))) in (2, 3)
                    if self.curr_generation[i][j] == 1
                    else sum(self.get_neighbours((i, j))) == 3
                )
                for j in range(self.cols)
            ]
            for i in range(self.rows)
        ]

    def step(self) -> None:
        """
        Выполнить один шаг игры.
        """
        self.prev_generation = self.curr_generation
        self.curr_generation = self.get_next_generation()
        self.generations += 1

    @property
    def is_max_generations_exceeded(self) -> bool:
        """
        Не превысило ли текущее число поколений максимально допустимое.
        """
        if self.max_generations is None:
            return False

        return self.generations >= self.max_generations

    @property
    def is_changing(self) -> bool:
        """
        Изменилось ли состояние клеток с предыдущего шага.
        """
        return self.curr_generation != self.prev_generation

    @staticmethod
    def from_file(filename: pathlib.Path) -> "GameOfLife":
        """
        Прочитать состояние клеток из указанного файла.
        """
        with open(filename, "r", encoding="utf-8") as f:
            grid = [[int(cell) for cell in line.strip()] for line in f if line.strip()]

        life = GameOfLife((len(grid), len(grid[0])), randomize=False)

        life.curr_generation = grid

        return life

    def save(self, filename: pathlib.Path) -> None:
        """
        Сохранить текущее состояние клеток в указанный файл.
        """
        with open(filename, "w", encoding="utf-8") as f:
            for row in self.curr_generation:
                f.write("".join(str(cell) for cell in row) + "\n")
