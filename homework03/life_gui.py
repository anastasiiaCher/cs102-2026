import pygame
from pygame.locals import QUIT

from life import GameOfLife
from ui import UI


class GUI(UI):
    def __init__(
        self,
        life: GameOfLife,
        cell_size: int = 10,
        speed: int = 10,
    ) -> None:
        super().__init__(life)

    def draw_lines(self) -> None:
        self.draw_lines()

    def draw_grid(self) -> None:
        self.draw_grid()

    def run(self) -> None:
        """Запустить игру"""
        pygame.init()
        clock = pygame.time.Clock()
        pygame.display.set_caption("Game of Life")
        self.screen.fill(pygame.Color("white"))
        # Создание списка клеток
        self.grid = self.create_grid(randomize=True)
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == QUIT:
                    running = False
            self.draw_grid()
            self.draw_lines()
            self.step()
        pygame.quit()
