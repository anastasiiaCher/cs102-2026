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
        self.max_generations = float("inf") if max_generations is None else max_generations
        # Текущее число поколений
        self.generations = 1

    def create_grid(self, randomize: bool = False) -> Grid:
        if randomize:
            return [[random.randint(0, 1) for _ in range(self.cols)] for _ in range(self.rows)]
        return [[0 for _ in range(self.cols)] for _ in range(self.rows)]

    def get_neighbours(self, cell: Cell) -> Cells:
        row, col = cell
        neighbours = []
        for neighbour_row in range(max(0, row - 1), min(self.rows, row + 2)):
            for neighbour_col in range(max(0, col - 1), min(self.cols, col + 2)):
                if (neighbour_row, neighbour_col) != cell:
                    neighbours.append(self.curr_generation[neighbour_row][neighbour_col])
        return neighbours

    def get_next_generation(self) -> Grid:
        next_generation = self.create_grid(randomize=False)
        for row in range(self.rows):
            for col in range(self.cols):
                neighbours_count = sum(self.get_neighbours((row, col)))
                if neighbours_count == 3:
                    next_generation[row][col] = 1
                elif neighbours_count == 2:
                    next_generation[row][col] = self.curr_generation[row][col]
        return next_generation

    def step(self) -> None:
        """
        Выполнить один шаг игры.
        """
        self.prev_generation = [row[:] for row in self.curr_generation]
        self.curr_generation = self.get_next_generation()
        self.generations += 1

    @property
    def is_max_generations_exceeded(self) -> bool:
        """
        Не превысило ли текущее число поколений максимально допустимое.
        """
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
        filename = pathlib.Path(filename)
        grid = []
        with filename.open("r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()
                if line:
                    grid.append([int(cell) for cell in line])
        if not grid:
            return GameOfLife((0, 0), randomize=False)
        rows = len(grid)
        cols = len(grid[0])
        if any(len(row) != cols for row in grid):
            raise ValueError("Все строки файла должны иметь одинаковую длину")
        game = GameOfLife((rows, cols), randomize=False)
        game.curr_generation = grid
        game.prev_generation = [row[:] for row in grid]
        return game

    def save(self, filename: pathlib.Path) -> None:
        """
        Сохранить текущее состояние клеток в указанный файл.
        """
        filename = pathlib.Path(filename)
        with filename.open("w", encoding="utf-8") as file:
            for row in self.curr_generation:
                file.write("".join(str(cell) for cell in row) + "\n")
