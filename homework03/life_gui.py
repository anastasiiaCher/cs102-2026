import pygame
from life import GameOfLife
from pygame.locals import *
from ui import UI


class GUI(UI):
    def __init__(self, life: GameOfLife, cell_size: int = 10, speed: int = 10) -> None:
        super().__init__(life)
        self.cell_size = cell_size
        self.speed = speed
        self.width = self.life.cols * cell_size
        self.height = self.life.rows * cell_size

    def draw_lines(self) -> None:
        # Copy from previous assignment
        color = pygame.Color("black")
        for x in range(0, self.width, self.cell_size):
            pygame.draw.line(self.screen, color, (x, 0), (x, self.height))
        for y in range(0, self.height, self.cell_size):
            pygame.draw.line(self.screen, color, (0, y), (self.width, y))

    def draw_grid(self) -> None:
        # Copy from previous assignment
        alive_color = pygame.Color("green")
        dead_color = pygame.Color("white")

        for row_index, row in enumerate(self.life.curr_generation):
            for col_index, value in enumerate(row):
                x = col_index * self.cell_size
                y = row_index * self.cell_size
                color = alive_color if value == 1 else dead_color
                pygame.draw.rect(self.screen, color, (x, y, self.cell_size, self.cell_size))

    def run(self) -> None:
        # Copy from previous assignment
        pygame.init()
        try:
            self.screen = pygame.display.set_mode((self.width, self.height))
            pygame.display.set_caption("Game of Life")
            clock = pygame.time.Clock()

            while True:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        return

                self.draw_grid()
                self.draw_lines()
                pygame.display.flip()

                if self.life.is_changing and not self.life.is_max_generations_exceeded:
                    self.life.step()

                clock.tick(self.speed)
        finally:
            pygame.quit()
