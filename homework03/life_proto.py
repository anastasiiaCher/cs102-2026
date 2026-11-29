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

    def draw_lines(self) -> None:
        """ Отрисовать сетку """
        for x in range(0, self.width, self.cell_size):
            pygame.draw.line(self.screen, pygame.Color("black"), (x, 0), (x, self.height))
        for y in range(0, self.height, self.cell_size):
            pygame.draw.line(self.screen, pygame.Color("black"), (0, y), (self.width, y))

    def run(self) -> None:
        """ Запустить игру """
        pygame.init()
        clock = pygame.time.Clock()
        pygame.display.set_caption("Game of Life")
        self.screen.fill(pygame.Color("white"))

        running = True
        while running:
            for event in pygame.event.get():
                if event.type == QUIT:
                    running = False

            self.draw_grid()
            self.draw_lines()

            if self.life.is_changing and not self.life.is_max_generations_exceeded:
                self.life.step()

            pygame.display.flip()
            clock.tick(self.speed)
        pygame.quit()

    def create_grid(self, randomize: bool = False) -> Grid:
        if randomize:
            return [
                [random.randint(0, 1) for _ in range(self.cell_width)]
                for _ in range(self.cell_height)
            ]

        return [
            [0 for _ in range(self.cell_width)]
            for _ in range(self.cell_height)
        ]

    def draw_grid(self) -> None:
        for row in range(self.cell_height):
            for col in range(self.cell_width):
                x = col * self.cell_size
                y = row * self.cell_size
                if self.grid[row][col] == 0:
                    color = pygame.Color('white')
                else:
                    color = pygame.Color('green')
                pygame.draw.rect(
                    self.screen,
                    color,
                    (x, y, self.cell_size, self.cell_size)
                )

    def get_neighbours(self, cell: Cell) -> Cells:
        row, col = cell
        neighbours = []
        for i in range(3):
            for j in range(3):
                a = row - 1 + i
                b = col - 1 + j
                if not (i == 1 and j == 1) \
                        and 0 <= a < self.cell_height \
                        and 0 <= b < self.cell_width:
                    neighbours.append(self.grid[a][b])
        return neighbours

    def get_next_generation(self) -> Grid:
        newgrid = [
            [0 for _ in range(self.cell_width)]
            for _ in range(self.cell_height)
        ]
        for row in range(self.cell_height):
            for col in range(self.cell_width):
                alive = sum(self.get_neighbours((row, col)))
                if self.grid[row][col] == 1:
                    if alive in (2,3):
                        newgrid[row][col] = 1
                else:
                    if alive == 3:
                        newgrid[row][col] = 1
        return newgrid
