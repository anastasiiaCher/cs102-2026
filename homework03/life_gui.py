"""Графический интерфейс игры «Жизнь»."""

import pygame
import pygame.constants
from life import GameOfLife
from ui import UI


class GUI(UI):
    """Графический интерфейс игры."""

    def __init__(self, life: GameOfLife, cell_size: int = 10, speed: int = 10) -> None:
        super().__init__(life)
        self.cell_size = cell_size
        self.speed = speed
        self.width = self.life.cols * self.cell_size
        self.height = self.life.rows * self.cell_size
        self.screen = pygame.display.set_mode((self.width, self.height))

    def draw_lines(self) -> None:
        # Copy from previous assignment
        for x in range(0, self.width, self.cell_size):
            pygame.draw.line(self.screen, pygame.Color("black"), (x, 0), (x, self.height))
        for y in range(0, self.height, self.cell_size):
            pygame.draw.line(self.screen, pygame.Color("black"), (0, y), (self.width, y))

    def draw_grid(self) -> None:
        # Copy from previous assignment
        for row in range(self.life.rows):
            for col in range(self.life.cols):
                color = pygame.Color("green" if self.life.curr_generation[row][col] else "white")
                rect = (col * self.cell_size, row * self.cell_size, self.cell_size, self.cell_size)
                pygame.draw.rect(self.screen, color, rect)

    def run(self) -> None:
        # Copy from previous assignment
        pygame.display.init()
        clock = pygame.time.Clock()
        pygame.display.set_caption("Game of Life")
        running = True
        paused = False
        edited = False
        while running:
            for event in pygame.event.get():
                if event.type == pygame.constants.QUIT:
                    running = False
                elif (
                    event.type == pygame.constants.KEYDOWN and event.key == pygame.constants.K_SPACE
                ):
                    paused = not paused
                elif (
                    event.type == pygame.constants.MOUSEBUTTONDOWN and event.button == 1 and paused
                ):
                    x, y = event.pos
                    row, col = y // self.cell_size, x // self.cell_size
                    if 0 <= row < self.life.rows and 0 <= col < self.life.cols:
                        self.life.curr_generation[row][col] = (
                            1 - self.life.curr_generation[row][col]
                        )
                        edited = True

            if not running:
                break

            self.draw_grid()
            self.draw_lines()
            pygame.display.flip()

            if (
                not paused
                and not self.life.is_max_generations_exceeded
                and (self.life.is_changing or edited)
            ):
                self.life.step()
                edited = False

            if paused:
                pygame.display.set_caption("Game of Life - Paused")
            else:
                pygame.display.set_caption("Game of Life")
            clock.tick(self.speed)
        pygame.display.quit()
