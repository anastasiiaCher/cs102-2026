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
            return [[random.randint(0,1) for _ in range(self.cols)] for _ in range(self.rows)]
        else:
            return [[0 for _ in range(self.cols)] for _ in range(self.rows)]
    

    def get_neighbours(self, cell: Cell) -> Cells:
        row, col = cell
        neighbours = []
        for i in range(-1, 2):
            for j in range(-1, 2):
                if i == 0 and j == 0:
                    continue
                new_row = row + i
                new_col = col + j
                if 0 <= new_row < self.rows and 0 <= new_col < self.cols:
                    neighbours.append((new_row, new_col))
        return neighbours

    def get_next_generation(self) -> Grid:
        new_grid = self.create_grid()
        for row in range(self.rows):
            for col in range(self.cols):
                cell = (row, col)
                neighbours = self.get_neighbours(cell)

                alive_neighbours = sum(
                    self.curr_generation[n_row][n_col]
                    for n_row, n_col in neighbours
                )
                is_alive = self.curr_generation[row][col] == 1

                if is_alive:
                    if alive_neighbours in (2, 3):
                        new_grid[row][col] = 1
                else:
                    if alive_neighbours == 3:
                        new_grid[row][col] = 1
        return new_grid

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
        if self.max_generations is None:
            return False
        return self.generations > self.max_generations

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
        with open(filename, 'r') as f:
            lines = f.read().strip().split('\n')
        rows = len(lines)
        cols = len(lines[0]) if lines else 0
        life = GameOfLife((rows, cols), randomize=False)

        for i, line in enumerate(lines):
            for j, char in enumerate(line.strip()):
                life.curr_generation[i][j] = int(char)
        life.prev_generation = life.create_grid()
        return life

    def save(self, filename: pathlib.Path) -> None:
        """
        Сохранить текущее состояние клеток в указанный файл.
        """
        with open(filename, 'w') as f:
            for row in self.curr_generation:
                f.write(''.join(str(sell) for sell in row) + '\n')
