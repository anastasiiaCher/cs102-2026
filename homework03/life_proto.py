import random
import typing as tp

import pygame

# Константы pygame загружаются из C-расширения, pylint их не видит.
from pygame.locals import QUIT  # pylint: disable=no-name-in-module

Cell = tp.Tuple[int, int]
Cells = tp.List[int]
Grid = tp.List[Cells]


class GameOfLife:
    def __init__(self, width: int = 640, height: int = 480, cell_size: int = 10, speed: int = 10) -> None:
        self.width = width
        self.height = height
        self.cell_size = cell_size
        self.screen_size = (width, height)
        self.screen = pygame.display.set_mode(self.screen_size)
        self.cell_width = width // cell_size
        self.cell_height = height // cell_size
        self.speed = speed
        self.grid = self.create_grid()

    def draw_lines(self) -> None:
        """Отрисовать сетку."""
        for x in range(0, self.width, self.cell_size):
            pygame.draw.line(self.screen, pygame.Color("black"), (x, 0), (x, self.height))
        for y in range(0, self.height, self.cell_size):
            pygame.draw.line(self.screen, pygame.Color("black"), (0, y), (self.width, y))

    def run(self) -> None:
        """Запустить игру."""
        pygame.display.init()
        clock = pygame.time.Clock()
        pygame.display.set_caption("Game of Life: prototype")
        self.grid = self.create_grid(randomize=True)
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == QUIT:
                    running = False
            if not running:
                break
            self.screen.fill(pygame.Color("white"))
            self.draw_grid()
            self.draw_lines()
            pygame.display.flip()
            self.grid = self.get_next_generation()
            clock.tick(self.speed)
        pygame.display.quit()

    def create_grid(self, randomize: bool = False) -> Grid:
        """Создать матрицу мертвых или случайных клеток."""
        grid = []
        for _ in range(self.cell_height):
            row = []
            for _ in range(self.cell_width):
                row.append(random.randint(0, 1) if randomize else 0)
            grid.append(row)
        return grid

    def draw_grid(self) -> None:
        """Закрасить каждую клетку в зависимости от ее состояния."""
        for row in range(self.cell_height):
            for col in range(self.cell_width):
                color = pygame.Color("green" if self.grid[row][col] else "white")
                rect = (col * self.cell_size, row * self.cell_size, self.cell_size, self.cell_size)
                pygame.draw.rect(self.screen, color, rect)

    def get_neighbours(self, cell: Cell) -> Cells:
        """Вернуть значения соседей, не выходя за границы поля."""
        row, col = cell
        neighbours = []
        for dr in range(-1, 2):
            for dc in range(-1, 2):
                if dr == 0 and dc == 0:
                    continue
                r, c = row + dr, col + dc
                if 0 <= r < self.cell_height and 0 <= c < self.cell_width:
                    neighbours.append(self.grid[r][c])
        return neighbours

    def get_next_generation(self) -> Grid:
        """Вычислить новое поле, не меняя старое."""
        new_grid = self.create_grid()
        for row in range(self.cell_height):
            for col in range(self.cell_width):
                alive_neighbours = sum(self.get_neighbours((row, col)))
                alive = self.grid[row][col] == 1
                if alive_neighbours == 3 or (alive and alive_neighbours == 2):
                    new_grid[row][col] = 1
        return new_grid


if __name__ == "__main__":
    GameOfLife(640, 480, 10, 5).run()
