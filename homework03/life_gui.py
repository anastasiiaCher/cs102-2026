import pygame
from life import GameOfLife
from pygame.locals import *
from ui import UI


class GUI(UI):
    def __init__(self, life: GameOfLife, cell_size: int = 10, speed: int = 10) -> None:
        super().__init__(life)

        self.cell_size = cell_size

        self.speed = speed

        # Вычисляем ширину окна
        self.width = self.life.cols * self.cell_size

        # Вычисляем высоту окна
        self.height = self.life.rows * self.cell_size

        # Сохраняем размеры окна
        self.screen_size = (self.width, self.height)

        # Создаём окно
        self.screen = pygame.display.set_mode(self.screen_size)


    def draw_lines(self) -> None:
        # Copy from previous assignment
        pass

    def draw_grid(self) -> None:
        # Copy from previous assignment
        pass

    def run(self) -> None:
        # Copy from previous assignment
        pass
