import pygame
from pygame.locals import *

from life import GameOfLife
from ui import UI


class GUI(UI):
    def __init__(self, life: GameOfLife, cell_size: int = 10, speed: int = 10):
        super().__init__(life)
        self.cell_size = cell_size
        self.speed = speed
        self.paused = False
        self.screen = pygame.display.set_mode(
            (self.life.cols * cell_size, self.life.rows * cell_size)
        )
        pygame.display.set_caption("Game of Life")
        self.clock = pygame.time.Clock()

    def draw_lines(self):
        for x in range(0, self.life.cols * self.cell_size, self.cell_size):
            pygame.draw.line(
                self.screen,
                pygame.Color("black"),
                (x, 0),
                (x, self.life.rows * self.cell_size),
            )
        for y in range(0, self.life.rows * self.cell_size, self.cell_size):
            pygame.draw.line(
                self.screen,
                pygame.Color("black"),
                (0, y),
                (self.life.cols * self.cell_size, y),
            )

    def draw_grid(self):
        self.screen.fill(pygame.Color("white"))
        for row in range(self.life.rows):
            for col in range(self.life.cols):
                if self.life.curr_generation[row][col]:
                    pygame.draw.rect(
                        self.screen,
                        pygame.Color("green"),
                        (
                            col * self.cell_size,
                            row * self.cell_size,
                            self.cell_size,
                            self.cell_size,
                        ),
                    )
        self.draw_lines()

    def run(self):
        pygame.init()
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == QUIT:
                    running = False
                elif event.type == KEYDOWN and event.key == K_SPACE:
                    self.paused = not self.paused
                elif event.type == MOUSEBUTTONDOWN and self.paused:
                    x, y = event.pos
                    col = x // self.cell_size
                    row = y // self.cell_size
                    self.life.curr_generation[row][col] = (
                        1 - self.life.curr_generation[row][col]
                    )

            if not self.paused:
                self.life.step()

            self.draw_grid()
            pygame.display.flip()
            self.clock.tick(self.speed)

        pygame.quit()
