"""
life_proto.py
"""

import random
import typing as tp

import pygame
from pygame.locals import QUIT

Cell = tp.Tuple[int, int]
Cells = tp.List[int]
Grid = tp.List[Cells]


class GameOfLife:
    def __init__(
        self,
        width: int = 640,
        height: int = 480,
        cell_size: int = 10,
        speed: int = 10,
    ) -> None:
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

        # Скорость протекания игры
        self.speed = speed

    def draw_lines(self) -> None:
        """Отрисовать сетку"""
        for x in range(0, self.width, self.cell_size):
            pygame.draw.line(
                self.screen, pygame.Color("black"), (x, 0), (x, self.height)
            )
        for y in range(0, self.height, self.cell_size):
            pygame.draw.line(
                self.screen, pygame.Color("black"), (0, y), (self.width, y)
            )

    def run(self) -> None:
        """Запустить игру"""
        pygame.init()
        pygame.display.set_caption("Game of Life")
        self.screen.fill(pygame.Color("white"))
        # Создание списка клеток
        self.grid = self.create_grid(randomize=True)
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == QUIT:
                    running = False
            self.draw_grid()
            self.draw_lines()
            # Выполнение одного шага игры (обновление состояния ячеек)
        pygame.quit()

    def create_grid(self, randomize: bool = False) -> Grid:
        """
        Создание списка клеток.

        Клетка считается живой, если ее значение равно 1,
        в противном случае клетка считается мертвой, то есть,
        ее значение равно 0.

        Parameters
        ----------
        randomize : bool
            Если значение истина, то создается матрица, где каждая
            клетка может быть равновероятно живой или мертвой,
            иначе все клетки создаются мертвыми.

        Returns
        ----------
        out : Grid
            Матрица клеток размером `cell_height` х `cell_width`.
        """
        if randomize:
            return [
                [random.randint(0, 1) for _ in range(self.cell_width)]
                for _ in range(self.cell_height)
            ]
        else:
            return [
                [0 for _ in range(self.cell_width)]
                for _ in range(self.cell_height)
            ]

    def draw_grid(self) -> None:
        """
        Отрисовка списка клеток с закрашиванием их
        в соответствующе цвета.
        """
        for i in range(self.cell_height):
            for j in range(self.cell_width):
                pygame.draw.rect(
                    self.screen,
                    (
                        pygame.Color("green")
                        if self.grid[i][j]
                        else pygame.Color("white")
                    ),
                    (
                        i * self.cell_size,
                        j * self.cell_size,
                        self.cell_size,
                        self.cell_size,
                    ),
                )

    def get_neighbours(self, cell: Cell) -> Cells:
        """
        Вернуть список соседних клеток для клетки `cell`.

        Соседними считаются клетки по горизонтали, вертикали и
        диагоналям, то есть, во всех направлениях.

        Parameters
        ----------
        cell : Cell
            Клетка, для которой необходимо получить список соседей.
            Клетка представлена кортежем, содержащим ее координаты
            на игровом поле.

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
                if 0 <= i < self.cell_height and 0 <= j < self.cell_width:
                    out.append(self.grid[i][j])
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
        for i in range(self.cell_height):
            for j in range(self.cell_width):
                current = self.grid[i][j]
                alive_neighbours = self.get_neighbours((i, j)).count(1)
                if current == 1 and alive_neighbours in (2, 3):
                    grid1[i][j] = 1
                if current == 0 and alive_neighbours == 3:
                    grid1[i][j] = 1
        return grid1


if __name__ == "__main__":
    game = GameOfLife(320, 240, 20)
    game.run()