import random
import typing as tp

import pygame
from pygame.locals import *

Cell = tp.Tuple[int, int]
Cells = tp.List[int]
Grid = tp.List[Cells]


class GameOfLife:
    def __init__(
        self, width: int = 640, height: int = 480, cell_size: int = 10, speed: int = 10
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
        self.grid: Grid = []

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
        clock = pygame.time.Clock()
        pygame.display.set_caption("Game of Life")
        self.screen.fill(pygame.Color("white"))

        # Создание списка клеток
        grid = self.create_grid(randomize=True)
        self.grid = grid

        running = True
        while running:
            for event in pygame.event.get():
                if event.type == QUIT:
                    running = False
            self.draw_lines()

            # Отрисовка списка клеток
            # Выполнение одного шага игры (обновление состояния ячеек)
            self.draw_grid(grid)
            self.draw_lines()
            grid = self.get_next_generation(grid)
            self.grid = grid

            pygame.display.flip()
            clock.tick(self.speed)
        pygame.quit()

    def create_grid(self, randomize: bool = False) -> Grid:
        """
        Создание списка клеток.

        Клетка считается живой, если ее значение равно 1, в противном случае клетка
        считается мертвой, то есть, ее значение равно 0.
        """
        if randomize:
            grid = [
                [random.randint(0, 1) for _ in range(self.cell_width)]
                for _ in range(self.cell_height)
            ]
        else:
            grid = [
                [0 for _ in range(self.cell_width)]
                for _ in range(self.cell_height)
            ]
        self.grid = grid
        return grid

    def draw_grid(self, grid: Grid) -> None:
        """
        Отрисовка списка клеток с закрашиванием их в соответствующие цвета.
        """
        for r in range(len(grid)):
            for c in range(len(grid[r])):
                color = (
                    pygame.Color("green")
                    if grid[r][c] == 1
                    else pygame.Color("white")
                )
                rect = (
                    c * self.cell_size,
                    r * self.cell_size,
                    self.cell_size,
                    self.cell_size,
                )
                pygame.draw.rect(self.screen, color, rect)

    def get_neighbours(self, cell: Cell, grid: tp.Optional[Grid] = None) -> Cells:
        """
        Вернуть список соседних клеток для клетки `cell`.

        Соседними считаются клетки по горизонтали, вертикали и диагоналям,
        то есть, во всех направлениях.
        """
        source_grid = grid if grid is not None else self.grid
        row, col = cell
        neighbours: Cells = []
        rows = len(source_grid)
        cols = len(source_grid[0]) if rows > 0 else 0

        for r in range(row - 1, row + 2):
            for c in range(col - 1, col + 2):
                if r == row and c == col:
                    continue
                if 0 <= r < rows and 0 <= c < cols:
                    neighbours.append(source_grid[r][c])
        return neighbours

    def get_next_generation(self, grid: Grid) -> Grid:
        """
        Получить следующее поколение клеток.
        """
        new_grid: Grid = []
        rows = len(grid)
        cols = len(grid[0]) if rows > 0 else 0

        for r in range(rows):
            new_row: tp.List[int] = []
            for c in range(cols):
                alive_neighbours = sum(self.get_neighbours((r, c), grid))
                current_cell = grid[r][c]
                if current_cell == 1:
                    new_row.append(1 if alive_neighbours in (2, 3) else 0)
                else:
                    new_row.append(1 if alive_neighbours == 3 else 0)
            new_grid.append(new_row)
        return new_grid
