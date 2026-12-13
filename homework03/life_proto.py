import pygame
from life import Cell, Cells, Grid
from life import GameOfLife as Life


class GameOfLife:
    """Прототип с полем, размер которого задаётся в пикселях."""

    def __init__(self, width: int = 640, height: int = 480, cell_size: int = 10, speed: int = 10) -> None:
        self.width = width
        self.height = height
        self.cell_size = cell_size
        self.speed = speed
        self.screen_size = width, height
        self.screen = pygame.display.set_mode(self.screen_size)
        self.cell_width = width // cell_size
        self.cell_height = height // cell_size
        self.life = Life((self.cell_height, self.cell_width), randomize=False)

    @property
    def grid(self) -> Grid:
        return self.life.curr_generation

    @grid.setter
    def grid(self, value: Grid) -> None:
        self.life.curr_generation = value

    def create_grid(self, randomize: bool = False) -> Grid:
        return self.life.create_grid(randomize)

    def get_neighbours(self, cell: Cell) -> Cells:
        return self.life.get_neighbours(cell)

    def get_next_generation(self) -> Grid:
        return self.life.get_next_generation()

    def draw_lines(self) -> None:
        for x in range(0, self.width, self.cell_size):
            pygame.draw.line(self.screen, "black", (x, 0), (x, self.height))
        for y in range(0, self.height, self.cell_size):
            pygame.draw.line(self.screen, "black", (0, y), (self.width, y))

    def draw_grid(self) -> None:
        self.screen.fill("white")
        size = self.cell_size
        for row, line in enumerate(self.grid):
            for col, alive in enumerate(line):
                if alive:
                    pygame.draw.rect(self.screen, "green", (col * size, row * size, size, size))

    def run(self) -> None:
        pygame.init()
        clock = pygame.time.Clock()
        pygame.display.set_caption("Game of Life")
        self.grid = self.create_grid(randomize=True)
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
