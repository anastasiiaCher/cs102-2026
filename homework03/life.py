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
        return [[random.randint(0, 1) if randomize else 0 for _ in range(self.cols)] for _ in range(self.rows)]

    def get_neighbours(self, cell: Cell) -> Cells:
        row, col = cell
        return [
            self.curr_generation[row + dr][col + dc]
            for dr in (-1, 0, 1)
            for dc in (-1, 0, 1)
            if (dr, dc) != (0, 0) and 0 <= row + dr < self.rows and 0 <= col + dc < self.cols
        ]

    def get_next_generation(self) -> Grid:
        new_grid = self.create_grid()
        for row_index, row in enumerate(self.curr_generation):
            for col_index, cell in enumerate(row):
                neighbours = self.get_neighbours((row_index, col_index))
                alive = sum(neighbours)

                if alive == 3 or (cell == 1 and alive == 2):
                    new_grid[row_index][col_index] = 1

        return new_grid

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
        return self.max_generations is not None and self.generations >= self.max_generations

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
        with open(filename, "r", encoding="utf-8") as file:
            grid = [[int(cell) for cell in line.strip()] for line in file if line.strip()]

        if not grid:
            raise ValueError("Игровое поле не может быть пустым")

        rows = len(grid)
        cols = len(grid[0])

        if any(len(row) != cols for row in grid):
            raise ValueError("Строки игрового поля должны иметь одинаковую длину")

        if any(cell not in (0, 1) for row in grid for cell in row):
            raise ValueError("Поле должно содержать только нули и единицы")

        life = GameOfLife((rows, cols), randomize=False)
        life.curr_generation = grid

        return life

    def save(self, filename: pathlib.Path) -> None:
        """
        Сохранить текущее состояние клеток в указанный файл.
        """
        with open(filename, "w", encoding="utf-8") as file:
            for row in self.curr_generation:
                file.write("".join(str(cell) for cell in row) + "\n")
