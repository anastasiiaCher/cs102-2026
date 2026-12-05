"""Прототип игры "Жизнь" с графическим интерфейсом."""

import random
import typing as tp

import pygame
from pygame.locals import *

Cell = tp.Tuple[int, int]
Cells = tp.List[int]
Grid = tp.List[Cells]


class GameOfLife:
    """Реализация прототипа игры"""

    def __init__(self, width: int = 640, height: int = 480, cell_size: int = 10, speed: int = 10) -> None:
        self.width = width
        self.height = height
        self.cell_size = cell_size

        # Устанавливаем размер окна
        self.screen_size = width, height
        # Создание нового окна
        self.screen = pygame.display.set_mode(self.screen_size)

        # Вычисляем количество ячеек по вертикали и горизонтали
        self.cell_width = self.width // self.cell_size
        self.cell_height = self.height // self.cell_size
        self.grid = self.create_grid(randomize=True)
        # Скорость протекания игры
        self.speed = speed

    def draw_lines(self) -> None:
        """Отрисовать сетку"""
        for x in range(0, self.width, self.cell_size):
            pygame.draw.line(self.screen, pygame.Color("black"), (x, 0), (x, self.height))
        for y in range(0, self.height, self.cell_size):
            pygame.draw.line(self.screen, pygame.Color("black"), (0, y), (self.width, y))

    def run(self) -> None:
        """Запустить игру"""
        pygame.init()
        clock = pygame.time.Clock()
        pygame.display.set_caption("Game of Life")
        self.screen.fill(pygame.Color("white"))

        # Создание списка клеток
        # PUT YOUR CODE HERE

        running = True
        while running:
            for event in pygame.event.get():
                if event.type == QUIT:
                    running = False
            self.draw_lines()

            # Отрисовка списка клеток
            # Выполнение одного шага игры (обновление состояния ячеек)
            # PUT YOUR CODE HERE

            pygame.display.flip()
            clock.tick(self.speed)
        pygame.quit()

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
        # рандомизируем заданные клетки, задаем рандомно значение из 1 и 0,
        # если параметр randomize принимает значение true
        # иначе возвращаем пустое поле
        return [
            [
                random.randint(0, 1) if randomize else 0
                # создаем необходимое количество строк и столбцов
                for _ in range(self.cell_width)
            ]
            for _ in range(self.cell_height)
        ]

    def draw_grid(self) -> None:
        """
        Отрисовка списка клеток с закрашиванием их в соответствующе цвета.
        """
        # проходимся по всем строкам и столбцам
        # если возвращаем значение 1, то закрашиваем зеленым
        # иначе белым
        for row in range(self.cell_height):
            for col in range(self.cell_width):
                if self.grid[row][col]:
                    color = pygame.Color("green")
                else:
                    color = pygame.Color("white")
                # рисуем наши прямоугольники встроенной функцией pygame
                pygame.draw.rect(
                    self.screen, color, (col * self.cell_size, row * self.cell_size, self.cell_size, self.cell_size)
                )

    # где self.screen - то где мы рисуем,
    # col * self.cell_size, row * self.cell_size координаты по x и y
    # self.cell_size, self.cell_size - высота и широта прямоугольника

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
        # получаем координаты клетки и создаем пустой список,
        # куда будем заносить соседей
        row, col = cell
        neighbours = []
        # проходимся по столбцам и строкам в поисках соседей
        for i in range(row - 1, row + 2):
            for j in range(col - 1, col + 2):
                # если мы встречаем клетку,
                # соседей которой мы рассматриваем,
                # то мы ее не считаем, и продолжаем
                if (i, j) == (row, col):
                    continue
                # проверяем не обратились ли к клетке за пределами поля
                # или существует ли эта строка или столбец
                if 0 <= i < self.cell_height and 0 <= j < self.cell_width:
                    # добавляем значение соседа в список
                    neighbours.append(self.grid[i][j])
        return neighbours

    # возвращаем готовый список из всех соседей

    def get_next_generation(self) -> Grid:
        """
        Получить следующее поколение клеток.

        Returns
        ----------
        out : Grid
            Новое поколение клеток.
        """
        # создаем новое игровое поле
        new_grid = self.create_grid()
        # проходимся по элементам в строках и столбцах
        for row in range(self.cell_height):
            for col in range(self.cell_width):
                # считаем количество живых соседей
                n = sum(self.get_neighbours((row, col)))
                # если наша клетка живая
                if self.grid[row][col]:
                    # проверяем выживет ли клетка
                    new_grid[row][col] = int(n in (2, 3))
                # если клетка мертвая
                else:
                    # проверяем не родится ли новая клетка,
                    # условие для ее рождения ровно 3 соседа
                    new_grid[row][col] = int(n == 3)
        return new_grid


# добавила из шаблона
if __name__ == "__main__":
    game = GameOfLife(320, 240, 20)
    game.run()
