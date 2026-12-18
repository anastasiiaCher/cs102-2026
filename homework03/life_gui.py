import pygame
from pygame.locals import *

from life import GameOfLife
from ui import UI


class GUI(UI):
    def __init__(self, life: GameOfLife, cell_size: int = 10, speed: int = 10) -> None:
        super().__init__(life)

        self.cell_size = cell_size
        self.speed = speed

        self.width = self.life.cols * cell_size
        self.height = self.life.rows * cell_size

        self.screen = pygame.display.set_mode((self.width, self.height))

    def draw_lines(self) -> None:
        # Copy from previous assignment
        for x in range(0, self.width, self.cell_size):
            pygame.draw.line(self.screen, pygame.Color("black"), (x, 0), (x, self.height))

        for y in range(0, self.height, self.cell_size):
            pygame.draw.line(self.screen, pygame.Color("black"), (0, y), (self.width, y))

    def draw_grid(self) -> None:
        # Copy from previous assignment
        for i in range(self.life.rows):
            for j in range(self.life.cols):
                if self.life.curr_generation[i][j] == 1:
                    color = pygame.Color("green")
                else:
                    color = pygame.Color("white")

                rect = (
                    j * self.cell_size,
                    i * self.cell_size,
                    self.cell_size,
                    self.cell_size,
                )

                pygame.draw.rect(self.screen, color, rect)

    def run(self) -> None:
        # Copy from previous assignment
        pygame.init()
        clock = pygame.time.Clock()
        pygame.display.set_caption("Game of Life")

        running = True
        paused = False

        while running:
            for event in pygame.event.get():

                if event.type == pygame.QUIT:
                    running = False

                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE:
                        paused = not paused

                if event.type == pygame.MOUSEBUTTONDOWN and paused:
                    if event.button == 1:
                        x, y = event.pos

                        row = y // self.cell_size
                        col = x // self.cell_size

                        if 0 <= row < self.life.rows and 0 <= col < self.life.cols:
                            cell = self.life.curr_generation[row][col]
                            self.life.curr_generation[row][col] = 1 - cell

            self.draw_grid()
            self.draw_lines()
            pygame.display.flip()

            if not paused:
                if self.life.is_max_generations_exceeded:
                    running = False
                elif not self.life.is_changing:
                    running = False
                else:
                    self.life.step()

            clock.tick(self.speed)

        pygame.quit()
