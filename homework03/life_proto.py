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
        pygame.init()
        clock = pygame.time.Clock()
        pygame.display.set_caption("Game of Life")

        self.grid = self.create_grid(randomize=True)

        running = True

        while running:
            for event in pygame.event.get():
                if event.type == QUIT:
                    running = False

            self.draw_grid()
            self.draw_lines()

            pygame.display.flip()

            self.grid = self.get_next_generation()

            clock.tick(self.speed)

        pygame.quit()

    def create_grid(self, randomize: bool = False) -> Grid:
        return [
            [
                random.randint(0, 1) if randomize else 0
                for _ in range(self.cell_width)
            ]
            for _ in range(self.cell_height)
        ]

    def draw_grid(self) -> None:
        for row in range(self.cell_height):
            for col in range(self.cell_width):
                color = pygame.Color(
                    "green" if self.grid[row][col] else "white"
                )

                pygame.draw.rect(
                    self.screen,
                    color,
                    (
                        col * self.cell_size,
                        row * self.cell_size,
                        self.cell_size,
                        self.cell_size
                    )
                )

    def get_neighbours(self, cell: Cell) -> Cells:
        row, col = cell
        neighbours = []

        for dr in range(-1, 2):
            for dc in range(-1, 2):
                if dr == 0 and dc == 0:
                    continue

                r = row + dr
                c = col + dc

                if 0 <= r < self.cell_height and 0 <= c < self.cell_width:
                    neighbours.append(self.grid[r][c])

        return neighbours

    def get_next_generation(self) -> Grid:
        new_grid = self.create_grid()

        for row in range(self.cell_height):
            for col in range(self.cell_width):
                neighbours = sum(self.get_neighbours((row, col)))

                if self.grid[row][col] == 1:
                    if neighbours in (2, 3):
                        new_grid[row][col] = 1
                else:
                    if neighbours == 3:
                        new_grid[row][col] = 1

        return new_grid


if __name__ == "__main__":
    game = GameOfLife(640, 480, 20, 5)
    game.run()
