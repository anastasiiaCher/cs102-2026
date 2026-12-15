import copy
import random
import typing as tp

import pygame
from pygame.locals import QUIT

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
        self.grid = self.create_grid(randomize=True)

        running = True
        while running:
            for event in pygame.event.get():
                if event.type == QUIT:
                    running = False
            self.draw_lines()
            # Отрисовка списка клеток
            # Выполнение одного шага игры (обновление состояния ячеек)
            # PUT YOUR CODE HERE
            self.draw_grid()
            self.grid = self.get_next_generation()
            pygame.display.flip()
            clock.tick(self.speed)
        pygame.quit()

    def create_grid(self, randomize: bool = False) -> Grid:
        matrix = [
            [random.randint(0, randomize) for _ in range(0, self.cell_width)]
            for _ in range(0, self.cell_height)
        ]
        return matrix

    def draw_grid(self) -> None:
        colors = {1: "green", 0: "white"}
        for i in range(self.cell_height):
            for j in range(self.cell_width):
                pygame.draw.rect(
                    self.screen,
                    pygame.Color(colors[self.grid[i][j]]),
                    (
                        j * self.cell_size,
                        i * self.cell_size,
                        self.cell_size,
                        self.cell_size,
                    ),
                )
                pygame.draw.rect(
                    self.screen,
                    pygame.Color("black"),
                    (
                        j * self.cell_size,
                        i * self.cell_size,
                        self.cell_size,
                        self.cell_size,
                    ),
                    1,
                )

    def get_neighbours(self, cell: Cell) -> Cells:
        neighbors = []
        directions = [
            (-1, -1),
            (-1, 0),
            (-1, 1),
            (0, -1),
            (0, 1),
            (1, -1),
            (1, 0),
            (1, 1),
        ]
        for x, y in directions:
            nx, ny = cell[0] + x, cell[1] + y
            if 0 <= nx < self.cell_width and 0 <= ny < self.cell_height:
                neighbors.append(self.grid[ny][nx])

        return neighbors

    def get_next_generation(self) -> Grid:
        old_grid = self.grid
        new_grid = copy.deepcopy(old_grid)

        for i in range(self.cell_height):
            for j in range(self.cell_width):
                nbhd = self.get_neighbours((j, i))
                cnt = sum(nbhd)

                if old_grid[i][j] == 0:
                    if cnt == 3:
                        new_grid[i][j] = 1
                else:
                    if 2 <= cnt <= 3:
                        new_grid[i][j] = 1
                    else:
                        new_grid[i][j] = 0

        return new_grid
