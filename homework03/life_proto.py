import pygame
from life import Cell, Cells
from life import GameOfLife as Life
from life import Grid
from life_gui import GUI


class GameOfLife(GUI):
    """Прототип с полем, размер которого задаётся в пикселях."""

    def __init__(self, width: int = 640, height: int = 480, cell_size: int = 10, speed: int = 10) -> None:
        if cell_size < 1:
            raise ValueError("Размер клетки должен быть положительным")
        self.cell_width = width // cell_size
        self.cell_height = height // cell_size
        life = Life((self.cell_height, self.cell_width), randomize=False)
        super().__init__(life, cell_size, speed)
        if self.screen_size != (width, height):
            self.screen_size = width, height
            self.screen = pygame.display.set_mode(self.screen_size)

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

    def run(self) -> None:
        self.grid = self.create_grid(randomize=True)
        super().run()


if __name__ == "__main__":
    GameOfLife().run()
