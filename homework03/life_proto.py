import random
import typing as tp

import pygame
from pygame.locals import *

Cell = tp.Tuple[int, int]
Cells = tp.List[Cell]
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

        # Создание списка клеток
        self.grid = self.create_grid(randomize=True)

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

        running = True
        while running:
            for event in pygame.event.get():
                if event.type == QUIT:
                    running = False

            # Выполнение одного шага игры (обновление состояния ячеек)
            self.grid = self.get_next_generation()

            self.draw_grid()
            self.draw_lines()
            pygame.display.flip()
            clock.tick(self.speed)
        pygame.quit()

    def create_grid(self, randomize: bool = False) -> Grid:
        """Создание списка клеток"""
        grid = []
        for _ in range(self.cell_height):
            row = []
            for _ in range(self.cell_width):
                row.append(random.randint(0, 1) if randomize else 0)
            grid.append(row)
        return grid

    def draw_grid(self) -> None:
        """Отрисовка списка клеток с закрашиванием их в соответствующе цвета"""
        for row in range(self.cell_height):
            for col in range(self.cell_width):
                color = (
                    pygame.Color("green")
                    if self.grid[row][col]
                    else pygame.Color("white")
                )
                rect = pygame.Rect(
                    col * self.cell_size,
                    row * self.cell_size,
                    self.cell_size,
                    self.cell_size,
                )
                pygame.draw.rect(self.screen, color, rect)

    def get_neighbours(self, cell: Cell) -> Cells:
        """Вернуть список соседних клеток для клетки `cell`"""
        row, col = cell
        neighbours = []
        for dr in (-1, 0, 1):
            for dc in (-1, 0, 1):
                if dr == 0 and dc == 0:
                    continue
                r, c = row + dr, col + dc
                if 0 <= r < self.cell_height and 0 <= c < self.cell_width:
                    neighbours.append((r, c))
        return neighbours

    def get_next_generation(self) -> Grid:
        """Получить следующее поколение клеток"""
        new_grid = [[0] * self.cell_width for _ in range(self.cell_height)]
        for row in range(self.cell_height):
            for col in range(self.cell_width):
                alive_neighbours = sum(
                    self.grid[r][c] for r, c in self.get_neighbours((row, col))
                )
                if self.grid[row][col] == 1:
                    new_grid[row][col] = 1 if alive_neighbours in (2, 3) else 0
                else:
                    new_grid[row][col] = 1 if alive_neighbours == 3 else 0
        return new_grid
