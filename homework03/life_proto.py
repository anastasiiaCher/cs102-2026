import pygame
from life import Cell, Cells
from life import GameOfLife as LifeRules
from life import Grid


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
        self._life = LifeRules((self.cell_height, self.cell_width), randomize=False)

    @property
    def grid(self) -> Grid:
        return self._life.curr_generation

    @grid.setter
    def grid(self, grid: Grid) -> None:
        self._life.curr_generation = grid

    def create_grid(self, randomize: bool = False) -> Grid:
        return self._life.create_grid(randomize)

    def get_neighbours(self, cell: Cell) -> Cells:
        return self._life.get_neighbours(cell)

    def get_next_generation(self) -> Grid:
        return self._life.get_next_generation()

    def draw_lines(self) -> None:
        """Отрисовать сетку."""
        black = pygame.Color("black")
        for x in range(0, self.width, self.cell_size):
            pygame.draw.line(self.screen, black, (x, 0), (x, self.height))
        for y in range(0, self.height, self.cell_size):
            pygame.draw.line(self.screen, black, (0, y), (self.width, y))

    def draw_grid(self) -> None:
        """Закрасить живые клетки зелёным, а пустые белым."""
        self.screen.fill(pygame.Color("white"))
        green = pygame.Color("green")
        size = self.cell_size
        for row, cells in enumerate(self.grid):
            for col, alive in enumerate(cells):
                if alive:
                    pygame.draw.rect(self.screen, green, (col * size, row * size, size, size))

    def run(self) -> None:
        """Запустить прототип со случайным начальным полем."""
        pygame.init()
        try:
            self.screen = pygame.display.set_mode(self.screen_size)
            pygame.display.set_caption("Game of Life — Prototype")
            clock = pygame.time.Clock()
            self.grid = self.create_grid(randomize=True)
            while True:
                if any(event.type == pygame.QUIT for event in pygame.event.get()):
                    return
                self.draw_grid()
                self.draw_lines()
                pygame.display.flip()
                clock.tick(self.speed)
                self.grid = self.get_next_generation()
        finally:
            pygame.quit()


if __name__ == "__main__":
    GameOfLife(320, 240, 20).run()
