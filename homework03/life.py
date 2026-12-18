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

        for row in range(self.rows):
            cells = []

            for col in range(self.cols):
                if randomize:
                    cells.append(random.randint(0, 1))
                else:
                    cells.append(0)

            grid.append(cells)

        return grid

    def get_neighbours(self, cell: Cell) -> Cells:
        # Copy from previous assignment
        neighbours = []

        row, col = cell

        for i in range(-1, 2):
            for j in range(-1, 2):

                if i == 0 and j == 0:
                    continue

                new_row = row + i
                new_col = col + j

                if 0 <= new_row < self.rows and 0 <= new_col < self.cols:
                    neighbours.append(self.curr_generation[new_row][new_col])

        return neighbours

    def get_next_generation(self) -> Grid:
        # Copy from previous assignment
        new_grid = self.create_grid()

        for row in range(self.rows):
            for col in range(self.cols):

                neighbours = self.get_neighbours((row, col))
                alive = sum(neighbours)

                if self.curr_generation[row][col] == 1:
                    if alive == 2 or alive == 3:
                        new_grid[row][col] = 1
                    else:
                        new_grid[row][col] = 0

                else:
                    if alive == 3:
                        new_grid[row][col] = 1
                    else:
                        new_grid[row][col] = 0

        return new_grid

    def step(self) -> None:
        """
        Выполнить один шаг игры.
        """
        self.prev_generation = self.curr_generation
        self.curr_generation = self.get_next_generation()
        self.generations = self.generations + 1

    @property
    def is_max_generations_exceeded(self) -> bool:
        """
        Не превысило ли текущее число поколений максимально допустимое.
        """
        if self.max_generations is None:
            return False

        if self.generations >= self.max_generations:
            return True
        else:
            return False

    @property
    def is_changing(self) -> bool:
        """
        Изменилось ли состояние клеток с предыдущего шага.
        """
        if self.prev_generation != self.curr_generation:
            return True
        else:
            return False

    @staticmethod
    def from_file(filename: pathlib.Path) -> "GameOfLife":
        """
        Прочитать состояние клеток из указанного файла.
        """
        grid = []

        with open(filename, "r") as file:
            for line in file:
                line = line.strip()
                cells = []

                for symbol in line:
                    cells.append(int(symbol))

                grid.append(cells)

        rows = len(grid)
        cols = len(grid[0])

        life = GameOfLife((rows, cols), randomize=False)
        life.curr_generation = grid

        return life

    def save(self, filename: pathlib.Path) -> None:
        """
        Сохранить текущее состояние клеток в указанный файл.
        """
        with open(filename, "w") as file:
            for row in self.curr_generation:

                for cell in row:
                    file.write(str(cell))

                file.write("\n")
