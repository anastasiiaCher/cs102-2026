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
        grid = []
        for i in range(self.rows):
            row = []
            for j in range(self.cols):
                if randomize == True:
                    value = random.randint(0, 1)
                else:
                    value = 0
                row.append(value)
            grid.append(row)
        return grid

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
        neighbours = []

        for i in range(-1, 2):
            for j in range(-1, 2):
                if i == 0 and j == 0:
                    continue
                if 0 <= cell[0] + i < self.rows and 0 <= cell[1] + j < self.cols:
                    neighbours.append(self.curr_generation[cell[0] + i][cell[1] + j])
        return neighbours

    def get_next_generation(self) -> Grid:
        newgrid = self.create_grid()
        for row in range(self.rows):
            for col in range(self.cols):
                state = self.curr_generation[row][col]
                aliveneighbours = sum(self.get_neighbours((row, col)))  # внутренние () создают кортеж
                if (state == 1 and (aliveneighbours == 2 or aliveneighbours == 3)) or (
                    state == 0 and aliveneighbours == 3
                ):
                    newgrid[row][col] = 1
                else:
                    newgrid[row][col] = 0
        return newgrid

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
        if self.max_generations is None:
            return False
        if self.generations >= self.max_generations:
            return True
        return False

    @property
    def is_changing(self) -> bool:
        """
        Изменилось ли состояние клеток с предыдущего шага.
        """
        if self.prev_generation != self.curr_generation:
            return True
        return False

    @staticmethod
    def from_file(filename: pathlib.Path) -> "GameOfLife":
        """
        Прочитать состояние клеток из указанного файла.
        """
        textlines = filename.read_text().split()
        celllist: Grid = []
        for lines in textlines:
            numlist: Cells = []
            for i in lines:
                num = int(i)
                numlist.append(num)
            celllist.append(numlist)

        # Размер поля: строк столько, сколько строк в файле,
        # столбцов столько, сколько символов в одной строке
        rows = len(celllist)
        cols = len(celllist[0])
        # Создаём игру нужного размера и заменяем её случайное поле полем из файла
        game = GameOfLife((rows, cols))
        game.curr_generation = celllist
        return game

    def save(self, filename: pathlib.Path) -> None:
        """
        Сохранить текущее состояние клеток в указанный файл.
        """
        textlines = []
        for row in self.curr_generation:
            # Каждую клетку переводим обратно в символ и склеиваем в строку
            line = ""
            for cell in row:
                line += str(cell)
            textlines.append(line)
        # Строки поля соединяем переносами, в конце файла тоже перенос
        filename.write_text("\n".join(textlines) + "\n")
