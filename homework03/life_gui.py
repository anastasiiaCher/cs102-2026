import pygame
from pygame.locals import *

from life import GameOfLife
from ui import UI


class GUI(UI):
    def __init__(self, life: GameOfLife, cell_size: int = 10, speed: int = 10) -> None:
        super().__init__(life)
        self.cell_size = cell_size
        self.speed = speed

    def draw_lines(self) -> None:
        for x in range(0, self.width, self.cell_size):
            pygame.draw.line(self.screen, pygame.Color("black"), (x, 0), (x, self.height))

        for y in range(0, self.height, self.cell_size):
            pygame.draw.line(self.screen, pygame.Color("black"), (0, y), (self.width, y))

    def draw_grid(self) -> None:
        for row_index, row in enumerate(self.life.curr_generation):
            for col_index, cell in enumerate(row):
                color = pygame.Color("green") if cell == 1 else pygame.Color("white")
                x = col_index * self.cell_size
                y = row_index * self.cell_size

                pygame.draw.rect(
                    self.screen,
                    color,
                    (x, y, self.cell_size, self.cell_size),
                )

    def run(self) -> None:
        pygame.init()

        self.width = self.life.cols * self.cell_size
        self.height = self.life.rows * self.cell_size
        self.screen = pygame.display.set_mode((self.width, self.height))
        self.paused = False

        clock = pygame.time.Clock()
        running = True
        edited = False

        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE:
                        self.paused = not self.paused
                    elif event.key == pygame.K_ESCAPE:
                        running = False

                elif event.type == pygame.MOUSEBUTTONDOWN:
                    if self.paused and event.button == 1:
                        x, y = event.pos
                        row = y // self.cell_size
                        col = x // self.cell_size

                        if 0 <= row < self.life.rows and 0 <= col < self.life.cols:
                            cell = self.life.curr_generation[row][col]
                            self.life.curr_generation[row][col] = 1 - cell
                            edited = True

            if not running:
                break

            if self.paused:
                pygame.display.set_caption("Game of Life - Pause")
            else:
                pygame.display.set_caption("Game of Life")

            self.draw_grid()
            self.draw_lines()
            pygame.display.flip()

            if not self.paused:
                if self.life.is_max_generations_exceeded:
                    break

                if not edited and not self.life.is_changing:
                    break

                self.life.step()
                edited = False

            clock.tick(30 if self.paused else self.speed)

        pygame.quit()
