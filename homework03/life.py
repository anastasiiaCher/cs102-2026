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
        row, col = cell
        neighbours = []

        for i in range(row - 1, row + 2):
            for j in range(col - 1, col + 2):

                # Исключаем саму клетку
                if (i, j) == cell:
                    continue

                # Проверяем границы игрового поля
                if 0 <= i < self.rows and 0 <= j < self.cols:
                    # Добавляем значение соседней клетки
                    neighbours.append(self.curr_generation[i][j])

        return neighbours

    def get_next_generation(self) -> Grid:
        # Copy from previous assignment
        new_grid = self.create_grid()

        # Перебираем все клетки
        for i in range(self.rows):
            for j in range(self.cols):

                # Получаем список соседей
                neighbours = self.get_neighbours((i, j))

                # Считаем количество живых соседей
                count = sum(neighbours)

                # Если клетка живая
                if self.curr_generation[i][j] == 1:

                    # Проверяем условие выживания
                    if count == 2 or count == 3:
                        new_grid[i][j] = 1

                # Если клетка мёртвая
                else:

                    # Проверяем условие рождения
                    if count == 3:
                        new_grid[i][j] = 1

        return new_grid

    def step(self) -> None:
        """
        Выполнить один шаг игры.
        """
        # Сохраняем текущее поколение как предыдущее
        self.prev_generation = self.curr_generation

        # Получаем новое поколение
        self.curr_generation = self.get_next_generation()

        # Увеличиваем счётчик поколений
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
        return self.prev_generation != self.curr_generation

    @staticmethod
    def from_file(filename: pathlib.Path) -> "GameOfLife":
        """
        Прочитать состояние клеток из указанного файла.
        """
        grid: Grid = []

        with open(filename, "r") as file:
            for line in file:
                row = []

                for char in line:
                    # Пропускаем пробельные символы
                    if char.isspace():
                        continue

                    # Проверяем допустимые значения клеток
                    if char not in "01":
                        raise ValueError("Допустимы только 0 и 1")

                    row.append(int(char))

                # Пропускаем пустые строки
                if not row:
                    continue

                # Проверяем длину строки
                if grid and len(row) != len(grid[0]):
                    raise ValueError("Все строки должны быть одинаковой длины")

                grid.append(row)

        # Проверяем, не пустой ли файл
        if not grid:
            raise ValueError("В файле нет клеток")

        rows = len(grid)
        cols = len(grid[0])

        game = GameOfLife((rows, cols), randomize=False)
        game.curr_generation = grid

        return game

    def save(self, filename: pathlib.Path) -> None:
        """
        Сохранить текущее состояние клеток в указанный файл.
        """
        # Открываем файл для записи
        with open(filename, "w") as file:

            # Перебираем строки текущего поколения
            for row in self.curr_generation:

                # Создаём пустую строку
                line = ""

                # Перебираем клетки строки
                for cell in row:
                    # Преобразуем число в строку и добавляем
                    line += str(cell)

                # Записываем готовую строку с переносом
                file.write(line + "\n")
