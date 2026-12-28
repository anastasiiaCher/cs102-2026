import pygame
from life import Cell, Cells
from life import GameOfLife as LifeModel
from life import Grid


def draw_grid_lines(screen: pygame.Surface, cell_size: int) -> None:
    width, height = screen.get_size()
    black = pygame.Color("black")

    for x in range(0, width, cell_size):
        pygame.draw.line(screen, black, (x, 0), (x, height))

    for y in range(0, height, cell_size):
        pygame.draw.line(screen, black, (0, y), (width, y))


class GameOfLife:
    def __init__(self, width: int = 640, height: int = 480, cell_size: int = 10, speed: int = 10) -> None:
        self.width = width
        self.height = height
        self.cell_size = cell_size
        self.screen_size = width, height
        self.cell_width = width // cell_size
        self.cell_height = height // cell_size
        self.speed = speed
        self.model = LifeModel((self.cell_height, self.cell_width), randomize=False)
        self.screen = pygame.display.set_mode(self.screen_size)

    @property
    def grid(self) -> Grid:
        return self.model.curr_generation

    @grid.setter
    def grid(self, grid: Grid) -> None:
        self.model.curr_generation = grid

    def create_grid(self, randomize: bool = False) -> Grid:
        return self.model.create_grid(randomize=randomize)

    def get_neighbours(self, cell: Cell) -> Cells:
        return self.model.get_neighbours(cell)

    def get_next_generation(self) -> Grid:
        return self.model.get_next_generation()

    def draw_lines(self) -> None:
        draw_grid_lines(self.screen, self.cell_size)

    def draw_grid(self) -> None:
        self.screen.fill(pygame.Color("white"))
        green = pygame.Color("green")
        size = self.cell_size
        for row, values in enumerate(self.grid):
            for col, alive in enumerate(values):
                if alive:
                    pygame.draw.rect(self.screen, green, (col * size, row * size, size, size))

    def run(self) -> None:
        clock = pygame.time.Clock()
        pygame.display.set_caption("Game of Life — Prototype")
        self.grid = self.create_grid(randomize=True)
        try:
            while not any(event.type == pygame.QUIT for event in pygame.event.get()):
                self.draw_grid()
                self.draw_lines()
                pygame.display.flip()
                clock.tick(self.speed)
                self.grid = self.get_next_generation()
        finally:
            pygame.quit()


if __name__ == "__main__":
    GameOfLife().run()
