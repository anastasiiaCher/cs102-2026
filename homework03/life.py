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
        for x in range(0, self.width, self.cell_size):
            pygame.draw.line(self.screen, pygame.Color("black"), (x, 0), (x, self.height))
        for y in range(0, self.height, self.cell_size):
            pygame.draw.line(self.screen, pygame.Color("black"), (0, y), (self.width, y))

    def get_neighbours(self, cell: Cell) -> Cells:
        row, col = cell
        neighbours = []
        # перебираем смещения от -1 до 1 по строке и столбцу
        for dr in (-1, 0, 1):
            for dc in (-1, 0, 1):
                if dr == 0 and dc == 0:
                    continue  # сама клетка не сосед
                r = row + dr
                c = col + dc
                # берём только тех, кто не вышел за границы поля
                if 0 <= r < self.rows and 0 <= c < self.cols:
                    neighbours.append(self.curr_generation[r][c])
        return neighbours

    def get_next_generation(self) -> Grid:
        # Новое поле создаём отдельно, чтобы не портить текущее
        new_grid = self.create_grid()
        for i in range(self.rows):
            for j in range(self.cols):
                alive_count = sum(self.get_neighbours((i, j)))
                if self.curr_generation[i][j] == 1:
                    # живая клетка выживает при 2 или 3 соседях
                    if alive_count == 2 or alive_count == 3:
                        new_grid[i][j] = 1
                else:
                    # мёртвая оживает ровно при 3 соседях
                    if alive_count == 3:
                        new_grid[i][j] = 1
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
        return self.prev_generation != self.curr_generation

    @staticmethod
    def from_file(filename: pathlib.Path) -> "GameOfLife":
        """
        Прочитать состояние клеток из указанного файла.
        """
        grid = []
        with open(filename) as f:
            for line in f:
                line = line.strip()
                if line:
                    grid.append([int(ch) for ch in line])
        rows = len(grid)
        cols = len(grid[0])
        life = GameOfLife((rows, cols), randomize=False)
        life.curr_generation = grid
        return life

    def save(self, filename: pathlib.Path) -> None:
        """
        Сохранить текущее состояние клеток в указанный файл.
        """
        with open(filename, 'w') as f:
            for row in self.curr_generation:
                f.write(''.join(str(cell) for cell in row) + '\n')
