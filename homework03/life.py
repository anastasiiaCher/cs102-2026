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
        """
           Создание списка клеток.

           Клетка считается живой, если ее значение равно 1, в противном случае клетка
           считается мертвой, то есть, ее значение равно 0.

           Parameters
           ----------
           randomize : bool
               Если значение истина, то создается матрица, где каждая клетка может
               быть равновероятно живой или мертвой, иначе все клетки создаются мертвыми.

           Returns
           ----------
           out : Grid
               Матрица клеток размером `cell_height` х `cell_width`.
        """
        if randomize:
            return [[random.randint(0, 1) for _ in range(self.rows)] for _ in range(self.cols)]
        return [[0 for _ in range(self.rows)] for _ in range(self.cols)]

    def get_neighbours(self, cell: Cell) -> Cells:
        """
        Вернуть список соседних клеток для клетки `cell`.

           Соседними считаются клетки по горизонтали, вертикали и диагоналям,
           то есть, во всех направлениях.

        Parameters
        ----------
           cell : Cell
               Клетка, для которой необходимо получить список соседей. Клетка
               представлена кортежем, содержащим ее координаты на игровом поле.
           Returns
           ----------
           out : Cells
                Список соседних клеток.
            """
        out = []
        for i in range(cell[0] - 1, cell[0] + 2):
            for j in range(cell[1] - 1, cell[1] + 2):
                if i == cell[0] and j == cell[1]:
                    continue
                if i >= 0 and j >= 0 and i < self.cols and j < self.rows: out.append(self.curr_generation[i][j])
        return out

    def get_next_generation(self) -> Grid:
        """
                Получить следующее поколение клеток.

                Returns
                ----------
                out : Grid
                    Новое поколение клеток.
                """
        grid1 = self.create_grid()
        for i in range(self.rows):
            for j in range(self.cols):
                current = self.curr_generation[i][j]
                alive_neighbours = self.get_neighbours((i, j)).count(1)
                if current == 1 and alive_neighbours in (2, 3):
                    grid1[i][j] = 1
                if current == 0 and alive_neighbours == 3:
                    grid1[i][j] = 1
        return grid1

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
        with open(filename) as f:
            grid = [[int(c) for c in line.strip()] for line in f if line.strip()]
        life = GameOfLife((len(grid), len(grid[0])), randomize=False)
        life.curr_generation = grid
        return life

    def save(self, filename: pathlib.Path) -> None:
        """
        Сохранить текущее состояние клеток в указанный файл.
        """
        with open(filename, "w") as f:
            for row in self.curr_generation:
                f.write("".join(map(str, row)) + "\n")