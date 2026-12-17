import pygame
from life import Cell, Cells, Grid, get_neighbour_states, make_grid, next_generation
from life_gui import draw_cells, draw_grid_lines


class GameOfLife:
    def __init__(self, width: int = 640, height: int = 480, cell_size: int = 10, speed: int = 10) -> None:
        self.width = width
        self.height = height
        self.cell_size = cell_size
        self.screen_size = width, height
        self.screen = pygame.display.set_mode(self.screen_size)
        self.cell_width = width // cell_size
        self.cell_height = height // cell_size
        self.speed = speed
        self.grid = self.create_grid()

    def draw_lines(self) -> None:
        draw_grid_lines(self.screen, self.cell_size)

    def draw_grid(self) -> None:
        draw_cells(self.screen, self.grid, self.cell_size)

    def create_grid(self, randomize: bool = False) -> Grid:
        return make_grid(self.cell_height, self.cell_width, randomize)

    def get_neighbours(self, cell: Cell) -> Cells:
        return get_neighbour_states(self.grid, cell)

    def get_next_generation(self) -> Grid:
        return next_generation(self.grid)

    def run(self) -> None:
        pygame.init()
        try:
            clock = pygame.time.Clock()
            pygame.display.set_caption("Game of Life — prototype")
            self.grid = self.create_grid(randomize=True)
            while True:
                if any(event.type == pygame.QUIT for event in pygame.event.get()):
                    return
                self.draw_grid()
                self.draw_lines()
                pygame.display.flip()
                self.grid = self.get_next_generation()
                clock.tick(self.speed)
        finally:
            pygame.quit()


if __name__ == "__main__":
    GameOfLife().run()
