import pathlib
import random
import typing as tp

from email.utils import collapse_rfc2231_value
=======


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
        for i in range(self.rows):
            row = []
            for j in range(self.cols):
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
        for i in range(-1, 2):
            for j in range(-1, 2):
                if i == 0 and j == 0:
                    continue
                new_row = row + i
                new_col = col + j
                if (
                    new_row >= self.rows
                    or new_col >= self.cols
                    or new_row < 0
                    or new_col < 0
                ):
                    continue
                neighbours.append(self.curr_generation[new_row][new_col])
        return neighbours

    def get_next_generation(self) -> Grid:
        # Copy from previous assignment
        new_grid = []
        for i in range(self.rows):
            row = []
            for j in range(self.cols):
                neighbours = sum(self.get_neighbours((i, j)))
                cell = self.curr_generation[i][j]
                if cell == 1 and neighbours == 2 or cell == 1 and neighbours == 3:
                    row.append(1)
                elif cell == 0 and neighbours == 3:
                    row.append(1)
                else:
                    row.append(0)
            new_grid.append(row)
        return new_grid
=======
        pass

    def get_neighbours(self, cell: Cell) -> Cells:
        # Copy from previous assignment
        pass

    def get_next_generation(self) -> Grid:
        # Copy from previous assignment
        pass


    def step(self) -> None:
        """
        Выполнить один шаг игры.
        """

        self.prev_generation = [row.copy() for row in self.curr_generation]
        self.curr_generation = self.get_next_generation()
        self.generations += 1
=======
        pass


    @property
    def is_max_generations_exceeded(self) -> bool:
        """
        Не превысило ли текущее число поколений максимально допустимое.
        """

        if self.max_generations is None:
            return False

        return self.generations >= self.max_generations
=======
        pass


    @property
    def is_changing(self) -> bool:
        """
        Изменилось ли состояние клеток с предыдущего шага.
        """

        return self.prev_generation != self.curr_generation
=======
        pass

    @staticmethod
    def from_file(filename: pathlib.Path) -> "GameOfLife":
        """
        Прочитать состояние клеток из указанного файла.
        """

        grid = []
        with open(filename, "r") as file:
            for line in file:
                line = line.strip()
                row = []
                for character in line:
                    row.append(int(character))
                grid.append(row)
        rows = len(grid)
        cols = len(grid[0])
        life = GameOfLife((rows, cols), randomize=False)
        life.curr_generation = grid
        return life
=======
        pass


    def save(self, filename: pathlib.Path) -> None:
        """
        Сохранить текущее состояние клеток в указанный файл.
        """

        with open(filename, "w") as file:
            for row in self.curr_generation:
                text = ""
                for number in row:
                    text += str(number)
                file.write(text + "\n")
=======
        pass

