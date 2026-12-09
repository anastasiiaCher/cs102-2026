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
        # Матрица это список строк, каждая строка это список из cols клеток.
        # Внешний цикл идёт по строкам, внутренний по столбцам: так клетка (row, col)
        # лежит в grid[row][col]. При randomize=True клетка получает 0 или 1 с равной
        # вероятностью, иначе все клетки мёртвые.
        return [[random.randint(0, 1) if randomize else 0 for _ in range(self.cols)] for _ in range(self.rows)]

    def get_neighbours(self, cell: Cell) -> Cells:
        # Copy from previous assignment
        row, col = cell
        neighbours = []
        # Смещения -1, 0, 1 по строке и по столбцу дают 9 клеток: саму клетку и 8 соседей
        for d_row in (-1, 0, 1):
            for d_col in (-1, 0, 1):
                # Смещение (0, 0) это сама клетка, соседом она не считается
                if d_row == 0 and d_col == 0:
                    continue
                n_row, n_col = row + d_row, col + d_col
                # Поле конечное, без замыкания: клетки за краем просто не существуют.
                # Поэтому в углу получается 3 соседа, у стороны 5, внутри поля 8
                if 0 <= n_row < self.rows and 0 <= n_col < self.cols:
                    neighbours.append(self.curr_generation[n_row][n_col])
        return neighbours

    def get_next_generation(self) -> Grid:
        # Copy from previous assignment
        # Новое поколение строим в отдельной матрице. Если менять curr_generation
        # на месте, уже обновлённые клетки исказили бы подсчёт соседей у следующих,
        # а по правилам игры все клетки меняются одновременно.
        new_generation = self.create_grid()
        for row in range(self.rows):
            for col in range(self.cols):
                # Соседи это 0 и 1, поэтому их сумма равна числу живых соседей
                alive = sum(self.get_neighbours((row, col)))
                if self.curr_generation[row][col]:
                    # Живая клетка выживает при 2 или 3 соседях, иначе погибает
                    new_generation[row][col] = 1 if alive in (2, 3) else 0
                else:
                    # В пустой клетке ровно с 3 соседями рождается существо
                    new_generation[row][col] = 1 if alive == 3 else 0
        return new_generation

    def step(self) -> None:
        """
        Выполнить один шаг игры.
        """
        # Текущее поколение становится предыдущим, на его месте новое. Предыдущее
        # поколение нужно, чтобы потом сравнить два соседних шага (см. is_changing).
        self.prev_generation = self.curr_generation
        self.curr_generation = self.get_next_generation()
        self.generations += 1

    @property
    def is_max_generations_exceeded(self) -> bool:
        """
        Не превысило ли текущее число поколений максимально допустимое.
        """
        # Первое поколение (начальное состояние) тоже считается, поэтому сравнение нестрогое:
        # при max_generations=4 игра останавливается, когда поколений стало 4.
        # По умолчанию max_generations равен бесконечности, и условие не срабатывает никогда.
        return self.max_generations is not None and self.generations >= self.max_generations

    @property
    def is_changing(self) -> bool:
        """
        Изменилось ли состояние клеток с предыдущего шага.
        """
        # Списки списков сравниваются поэлементно. Если поле не изменилось за шаг,
        # то оно или застыло в стабильной конфигурации, или все клетки погибли.
        return self.prev_generation != self.curr_generation

    @staticmethod
    def from_file(filename: pathlib.Path) -> "GameOfLife":
        """
        Прочитать состояние клеток из указанного файла.
        """
        # Файл это строки из символов 0 и 1, одна строка файла на одну строку поля.
        # Пустые строки (например, в конце файла) пропускаем.
        with open(filename, encoding="utf-8") as file:
            lines = [line.strip() for line in file if line.strip()]
        grid = [[int(char) for char in line] for line in lines]
        # Размер поля берём из файла. randomize=False, чтобы не генерировать случайное поле,
        # которое тут же заменим прочитанным.
        life = GameOfLife((len(grid), len(grid[0])), randomize=False)
        life.curr_generation = grid
        return life

    def save(self, filename: pathlib.Path) -> None:
        """
        Сохранить текущее состояние клеток в указанный файл.
        """
        # Файл это строки из символов 0 и 1, одна строка файла на одну строку поля.
        # Пустые строки (например, в конце файла) пропускаем.
        with open(filename, encoding="utf-8") as file:
            lines = [line.strip() for line in file if line.strip()]
        grid = [[int(char) for char in line] for line in lines]
        # Размер поля берём из файла. randomize=False, чтобы не генерировать случайное поле,
        # которое тут же заменим прочитанным.
        life = GameOfLife((len(grid), len(grid[0])), randomize=False)
        life.curr_generation = grid
        return life
