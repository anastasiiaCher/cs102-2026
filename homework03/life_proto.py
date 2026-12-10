import pygame
from pygame.locals import *
from life import GameOfLife as Life
from life import Grid


class GameOfLife(Life):
    def __init__(
        self, width: int = 640, height: int = 480, cell_size: int = 10, speed: int = 10
    ) -> None:
        # Вычисляем количество ячеек по вертикали и горизонтали
        self.cell_width = width // cell_size
        self.cell_height = height // cell_size
        # Вызываем __init__ родительского класса с вычисленными размерами в клетках
        super().__init__((self.cell_height, self.cell_width))
        self.width, self.height = self.screen_size = (width, height)
        self.speed = speed  # скорость протекания игры
        self.cell_size = cell_size  # размер одной клетки в пикселях
        self.screen = pygame.display.set_mode(self.screen_size)  # создание нового окна

    @property
    def grid(self) -> Grid:
        return self.curr_generation

    @grid.setter
    def grid(self, value: Grid) -> None:
        self.curr_generation = value

    def draw_lines(self) -> None:
        """Отрисовать сетку"""
        for x in range(0, self.width, self.cell_size):
            pygame.draw.line(self.screen, pygame.Color("black"), (x, 0), (x, self.height))
        for y in range(0, self.height, self.cell_size):
            pygame.draw.line(self.screen, pygame.Color("black"), (0, y), (self.width, y))

    def draw_grid(self) -> None:
        """Отрисовка списка клеток с закрашиванием их в соответствующие цвета"""
        for row in range(self.cell_height):
            for col in range(self.cell_width):
                if self.curr_generation[row][col] == 1:
                    pygame.draw.rect(
                        self.screen,
                        pygame.Color("green"),
                        (col * self.cell_size, row * self.cell_size, self.cell_size, self.cell_size),
                    )

    def get_next_generation(self) -> Grid:
        # Используем логику из родительского класса
        return super().get_next_generation()

    def run(self) -> None:
        """Запустить игру"""
        pygame.init()
        clock = pygame.time.Clock()
        pygame.display.set_caption("Game of Life")
        self.screen.fill(pygame.Color("white"))
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == QUIT:
                    running = False
            self.draw_lines()
            self.draw_grid()
            self.grid = self.get_next_generation()
            pygame.display.flip()
            clock.tick(self.speed)
        pygame.quit()


if __name__ == "__main__":
    game = GameOfLife(320, 240, 20)
    game.run()