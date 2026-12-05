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
        return [[random.randint(0, 1) if randomize else 0 for _ in range(self.cols)] for _ in range(self.rows)]

    def get_neighbours(self, cell: Cell) -> Cells:
        # Copy from previous assignment
        row, col = cell
        neighbours = []

        for row_offset in (-1, 0, 1):
            for col_offset in (-1, 0, 1):
                if row_offset == 0 and col_offset == 0:
                    continue

                neighbour_row = row + row_offset
                neighbour_col = col + col_offset

                if 0 <= neighbour_row < self.rows and 0 <= neighbour_col < self.cols:
                    neighbours.append(self.curr_generation[neighbour_row][neighbour_col])

        return neighbours

    def get_next_generation(self) -> Grid:
        # Copy from previous assignment
        next_grid = self.create_grid()

        for row in range(self.rows):
            for col in range(self.cols):
                live_neighbours = sum(self.get_neighbours((row, col)))
                is_alive = self.curr_generation[row][col] == 1
                next_grid[row][col] = int(live_neighbours == 3 or (is_alive and live_neighbours == 2))

        return next_grid

    def step(self) -> None:
        """
        Выполнить один шаг игры.
        """
        next_generation = self.get_next_generation()
        self.prev_generation = self.curr_generation
        self.curr_generation = next_generation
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
        lines = pathlib.Path(filename).read_text(encoding="utf-8").strip().splitlines()
        if not lines:
            raise ValueError("Файл с полем пуст")

        cols = len(lines[0])
        if any(len(line) != cols or set(line) - {"0", "1"} for line in lines):
            raise ValueError("Поле должно быть прямоугольным и содержать только 0 и 1")

        grid = [[int(value) for value in line] for line in lines]
        game = GameOfLife((len(grid), cols), randomize=False)
        game.curr_generation = grid
        return game

    def save(self, filename: pathlib.Path) -> None:
        """
        Сохранить текущее состояние клеток в указанный файл.
        """
        lines = ["".join(str(value) for value in row) for row in self.curr_generation]
        pathlib.Path(filename).write_text("\n".join(lines) + "\n", encoding="utf-8")
