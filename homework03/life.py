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

        row, col = cell #tuple
        neighbours = []
        vicini = [
            (-1, -1), (-1, 0), (-1, 1),
            (0, -1), (0, 1),
            (1, -1), (1, 0), (1, 1)
        ]
        for r, c in vicini:
            new_row = row + r
            new_col = col + c
            if 0 <= new_row < self.rows and 0 <= new_col < self.cols:
                neighbours.append(self.curr_generation[new_row][new_col])
        return neighbours

    def get_next_generation(self) -> Grid:
        # Copy from previous assignment
        new_grid = []
        for row in range(self.rows):
            new_row = []
            for col in range(self.cols):
                neighbours = self.get_neighbours((row, col))
                alive_neighbours = sum(neighbours)  # считаем живых

                is_alive = self.curr_generation[row][col] == 1  # bool

                # rules
                if is_alive:
                    # 2 или 3 соседа -> alive
                    if alive_neighbours == 2 or alive_neighbours == 3:
                        new_row.append(1)
                    else:
                        new_row.append(0)  # одиночество или перенаселение
                else:
                    # мертвая оживает, если у неё ровно 3 соседа
                    if alive_neighbours == 3:
                        new_row.append(1)
                    else:
                        new_row.append(0)
            new_grid.append(new_row)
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
        with open(filename, 'r') as f:
            lines = [line.strip() for line in f if line.strip()]

        rows = len(lines)
        cols = len(lines[0]) if rows > 0 else 0

        # a game with 0s only
        game = GameOfLife((rows, cols), randomize=False)

        #  curr_generation из файла
        for i, line in enumerate(lines):
            for j, char in enumerate(line):
                game.curr_generation[i][j] = int(char)

        # prev_generation тоже должен совпадать, чтобы is_changing работало корректно
        game.prev_generation = [row[:] for row in game.curr_generation]
        return game

    def save(self, filename: pathlib.Path) -> None:
        """
        Сохранить текущее состояние клеток в указанный файл.
        """
        with open(filename, 'w') as f:
            for row in self.curr_generation:
                f.write(''.join(str(cell) for cell in row) + '\n')
