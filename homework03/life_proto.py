import pygame
from life import Cell, Cells
from life import GameOfLife as Model
from life import Grid
from life_gui import GUI


class GameOfLife:
    """Первоначальный интерфейс игры с общей логикой обновления клеток."""

    def __init__(self, width: int = 640, height: int = 480, cell_size: int = 10, speed: int = 10) -> None:
        self.width = width
        self.height = height
        self.cell_size = cell_size
        self.speed = speed
        self.screen_size = (width, height)
        self.cell_width = width // cell_size
        self.cell_height = height // cell_size
        self.model = Model((self.cell_height, self.cell_width))
        self.view = GUI(self.model, cell_size, speed)
        self.screen = self.view.screen

    @property
    def grid(self) -> Grid:
        return self.model.curr_generation

    @grid.setter
    def grid(self, value: Grid) -> None:
        self.model.curr_generation = value

    def draw_lines(self) -> None:
        self.view.draw_lines()

    def draw_grid(self) -> None:
        self.view.draw_grid()

    def create_grid(self, randomize: bool = False) -> Grid:
        return self.model.create_grid(randomize)

    def get_neighbours(self, cell: Cell) -> Cells:
        return self.model.get_neighbours(cell)

    def get_next_generation(self) -> Grid:
        return self.model.get_next_generation()

    def run(self) -> None:
        self.view.run()


if __name__ == "__main__":
    GameOfLife().run()
