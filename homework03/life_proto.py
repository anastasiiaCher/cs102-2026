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
            self.draw_grid()
            self.grid = self.get_next_generation()

            pygame.display.flip()
            clock.tick(self.speed)
        pygame.quit()

    def create_grid(self, randomize: bool = False) -> Grid:
        return [
            [random.randint(0, 1) if randomize else 0 for _ in range(self.cell_width)] for _ in range(self.cell_height)
        ]

    def draw_grid(self) -> None:
        self.screen.fill("white")
        size = self.cell_size
        for i, row in enumerate(self.grid):
            for j, alive in enumerate(row):
                if alive:
                    pygame.draw.rect(self.screen, "green", (j * size, i * size, size, size))


    def get_neighbours(self, cell: Cell) -> Cells:
        row, col = cell
        return [
            self.grid[i][j]
            for i in range(max(0, row - 1), min(self.cell_height, row + 2))
            for j in range(max(0, col - 1), min(self.cell_width, col + 2))
            if (i, j) != cell
        ]

    def get_next_generation(self) -> Grid:
        result = self.create_grid()
        for i, row in enumerate(self.grid):
            for j, alive in enumerate(row):
                count = sum(self.get_neighbours((i, j)))
                result[i][j] = int(count == 3 or (count == 2 and alive == 1))
        return result

if __name__ == "__main__":
    GameOfLife().run()
