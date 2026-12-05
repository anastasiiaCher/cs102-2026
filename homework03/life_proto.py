import random

import pygame
from pygame.locals import QUIT

Cell = tuple[int, int]
Cells = list[int]
Grid = list[Cells]


class GameOfLife:
    def __init__(
        self,
        width: int = 640,
        height: int = 480,
        cell_size: int = 10,
        speed: int = 10,
    ) -> None:
        if width <= 0 or height <= 0 or cell_size <= 0 or speed <= 0:
            raise ValueError(
                "Ширина, высота, размер клетки и скорость должны быть положительными."
            )

        pygame.init()

        self.width = width
        self.height = height
        self.cell_size = cell_size

        self.screen_size = (width, height)
        self.screen = pygame.display.set_mode(self.screen_size)

        self.cell_width = self.width // self.cell_size
        self.cell_height = self.height // self.cell_size

        self.speed = speed
        self.grid: Grid = self.create_grid(randomize=True)

    def create_grid(self, randomize: bool = False) -> Grid:
        """
        Создание списка клеток.

        Если randomize=True, клетки случайным образом
        становятся живыми или мёртвыми.
        """
        grid: Grid = []

        for _ in range(self.cell_height):
            line: Cells = []

            for _ in range(self.cell_width):
                if randomize:
                    line.append(random.randint(0, 1))
                else:
                    line.append(0)

            grid.append(line)

        return grid

    def draw_lines(self) -> None:
        """Отрисовка линий игрового поля."""
        for x in range(0, self.width, self.cell_size):
            pygame.draw.line(
                self.screen,
                pygame.Color("black"),
                (x, 0),
                (x, self.height),
            )

        for y in range(0, self.height, self.cell_size):
            pygame.draw.line(
                self.screen,
                pygame.Color("black"),
                (0, y),
                (self.width, y),
            )

    def draw_grid(self) -> None:
        """Отрисовка клеток игрового поля."""
        for row in range(self.cell_height):
            for col in range(self.cell_width):
                if self.grid[row][col] == 1:
                    color = pygame.Color("green")
                else:
                    color = pygame.Color("white")

                pygame.draw.rect(
                    self.screen,
                    color,
                    (
                        col * self.cell_size,
                        row * self.cell_size,
                        self.cell_size,
                        self.cell_size,
                    ),
                )

    def get_neighbours(self, cell: Cell) -> Cells:
        """Вернуть значения всех соседних клеток для заданной клетки."""
        row, col = cell
        neighbours: Cells = []

        for r in range(row - 1, row + 2):
            for c in range(col - 1, col + 2):
                if (r, c) == (row, col):
                    continue

                if 0 <= r < len(self.grid) and 0 <= c < len(self.grid[0]):
                    neighbours.append(self.grid[r][c])

        return neighbours

    def get_next_generation(self) -> Grid:
        """Получение следующего поколения клеток."""
        new_grid: Grid = []

        for row in range(self.cell_height):
            new_line: Cells = []

            for col in range(self.cell_width):
                neighbours = self.get_neighbours((row, col))
                alive = sum(neighbours)

                if self.grid[row][col] == 1:
                    new_line.append(1 if alive in (2, 3) else 0)
                else:
                    new_line.append(1 if alive == 3 else 0)

            new_grid.append(new_line)

        return new_grid

    def run(self) -> None:
        """Запуск игрового цикла."""
        clock = pygame.time.Clock()
        pygame.display.set_caption("Game of Life")

        running = True

        while running:
            for event in pygame.event.get():
                if event.type == QUIT:
                    running = False

            self.grid = self.get_next_generation()

            self.screen.fill(pygame.Color("white"))
            self.draw_grid()
            self.draw_lines()

            pygame.display.flip()
            clock.tick(self.speed)

        pygame.quit()


if __name__ == "__main__":
    game = GameOfLife(320, 240, 20)
    game.run()
