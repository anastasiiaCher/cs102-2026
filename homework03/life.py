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
        grid = []  # пустой список для всего игрового поля

        for row in range(self.rows):
            line = []  # пустой список для одной строки

            for col in range(self.cols):
                if randomize:
                    cell = random.randint(0, 1)  # случайным образом выбирает 0 или 1, если randomize - True
                else:
                    cell = 0  # если False - все клетки будут мёртвыми

                line.append(cell)

            grid.append(line)

        return grid
        pass

    def get_neighbours(self, cell: Cell) -> Cells:
        neighbours = []

        row, col = cell

        for i in range(row - 1, row + 2):  # проходим по строкам и столбцам вокруг клетки
            for j in range(col - 1, col + 2):
                if (i, j) == cell:
                    continue  # исключаем саму клетку, потому что нам нужны соседи

                if (
                    0 <= i < self.rows and 0 <= j < self.cols
                ):  # проверяем границы поля(чтоб не заходило за границы поля)
                    neighbours.append(self.curr_generation[i][j])  # добавляем в список значение клетки

        return neighbours
        pass

    def get_next_generation(self) -> Grid:
        """
        Правилас
        1)Живая клетка с двумя или тремя живыми соседями выживает.
        2)Если у живой клетки меньше двух или больше трёх живых соседей, она погибает.
        3)В пустой клетке с тремя живыми соседями рождается новая клетка.
        """
        new_grid = []

        for row in range(self.rows):  # проходим по каждой клетке
            new_row = []

            for col in range(self.cols):

                neighbours = self.get_neighbours((row, col))
                alive_neighbours = sum(neighbours)  # считаем живых соседей(просто сумма единиц)

                if self.curr_generation[row][col] == 1:  # проверяем, жива ли текущая клетка
                    if alive_neighbours == 2 or alive_neighbours == 3:
                        new_cell = 1  # выживает
                    else:
                        new_cell = 0  # умирает
                else:  # вариант, если текущая клетка мертва
                    if alive_neighbours == 3:
                        new_cell = 1  # рождается новая клетка
                    else:
                        new_cell = 0  # остается мертвой

                new_row.append(new_cell)

            new_grid.append(new_row)

        return new_grid

    def step(self) -> None:
        """
        Выполнить один шаг игры.
        """
        self.prev_generation = self.curr_generation  # сохраняем текущее в предыдущее - новый шаг
        self.curr_generation = self.get_next_generation()  # создаем из текущего новый
        self.generations += 1  # счетчик

    @property  # метод атрибут으로 사용할 수 있게 (그 이름 항상 까먹어)
    def is_max_generations_exceeded(self) -> bool:
        """
        Не превысило ли текущее число поколений максимально допустимое.
        """
        return self.generations > self.max_generations
        pass

    @property
    def is_changing(self) -> bool:
        """
        Изменилось ли состояние клеток с предыдущего шага.
        """
        return self.prev_generation != self.curr_generation
        pass

    @staticmethod  # 이 벙법을 시용하는 이유는 그 파일은 인닛에서 존재하지 않다
    def from_file(filename: pathlib.Path) -> "GameOfLife":
        """
        Прочитать состояние клеток из указанного файла.
        """
        with filename.open("r") as file:
            grid = []

            for line in file:
                line = line.strip()

                if line:
                    row = [int(cell) for cell in line]
                    grid.append(row)

        rows = len(grid)
        cols = len(grid[0])

        game = GameOfLife((rows, cols), randomize=False)  # создаём объект игры
        game.curr_generation = grid  # затем заменяем содержимое этого заполненного нулями поля нужными значениями

        return game

    def save(self, filename: pathlib.Path) -> None:
        """
        Сохранить текущее состояние клеток в указанный файл.
        """
        with filename.open("w") as file:
            for row in self.curr_generation:
                line = "".join(str(cell) for cell in row)
                file.write(line + "\n")
