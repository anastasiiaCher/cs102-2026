"""Прототип игры Жизнь"""

import random
import typing as tp

import pygame

Cell = tp.Tuple[int, int]
Cells = tp.List[int]
Grid = tp.List[Cells]


class GameOfLife:
    """Размер окна и размер клетки  в пикселях."""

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
        self.speed = speed
        self.cell_width = width // cell_size
        self.cell_height = height // cell_size
        self.screen_size = width, height
        self.screen = pygame.display.set_mode(self.screen_size)
        self.grid = self.create_grid(randomize=True)

    def create_grid(self, randomize: bool = False) -> Grid:
        """Создать пустое поле или заполнить его случайными нулями и единицами."""
        if randomize:
            grid = []
            for _ in range(self.cell_height):
                row = [random.randint(0, 1) for _ in range(self.cell_width)]
                grid.append(row)
            return grid
        return [[0] * self.cell_width for _ in range(self.cell_height)]

    def get_neighbours(self, cell: Cell) -> Cells:
        """Собрать значения соседей в пределах поля, пропуская саму клетку."""
        row, col = cell
        neighbours = []
        for i in range(max(0, row - 1), min(self.cell_height, row + 2)):
            for j in range(max(0, col - 1), min(self.cell_width, col + 2)):
                if (i, j) != cell:
                    neighbours.append(self.grid[i][j])
        return neighbours

    def get_next_generation(self) -> Grid:
        """Вычислить все клетки по одному и тому же исходному полю."""
        result = self.create_grid()
        for row, cells in enumerate(self.grid):
            for col, alive in enumerate(cells):
                count = sum(self.get_neighbours((row, col)))
                if count == 3 or (alive == 1 and count == 2):
                    result[row][col] = 1
        return result

    def draw_lines(self) -> None:
        """Нарисовать сетку."""
        for x in range(0, self.width, self.cell_size):
            pygame.draw.line(self.screen, "black", (x, 0), (x, self.height))
        for y in range(0, self.height, self.cell_size):
            pygame.draw.line(self.screen, "black", (0, y), (self.width, y))

    def draw_grid(self) -> None:
        """Показать живые клетки зелёным цветом на белом фоне."""
        self.screen.fill("white")
        size = self.cell_size
        for row, cells in enumerate(self.grid):
            for col, alive in enumerate(cells):
                if alive:
                    pygame.draw.rect(self.screen, "green", (col * size, row * size, size, size))

    def run(self) -> None:
        """Показывать поколения до закрытия окна."""
        pygame.display.set_caption("Game of Life")
        clock = pygame.time.Clock()
        try:
            while True:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        return
                self.draw_grid()
                self.draw_lines()
                pygame.display.flip()
                clock.tick(self.speed)
                self.grid = self.get_next_generation()
        finally:
            pygame.quit()


if __name__ == "__main__":
    GameOfLife().run()
