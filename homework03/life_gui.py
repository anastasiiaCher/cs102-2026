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
        pygame.init()
        try:
            self.screen = pygame.display.set_mode((self.width, self.height))
            pygame.display.set_caption("Game of Life")
            clock = pygame.time.Clock()
            paused = False
            board_edited = False

            while True:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        return

                    if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                        paused = not paused
                        pygame.display.set_caption("Game of Life — PAUSED" if paused else "Game of Life")
                    elif paused and event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                        x, y = event.pos
                        row = y // self.cell_size
                        col = x // self.cell_size
                        if 0 <= row < self.life.rows and 0 <= col < self.life.cols:
                            grid = self.life.curr_generation
                            grid[row][col] = 1 - grid[row][col]
                            board_edited = True

                self.draw_grid()
                self.draw_lines()
                pygame.display.flip()

                if (
                    not paused
                    and not self.life.is_max_generations_exceeded
                    and (self.life.is_changing or board_edited)
                ):
                    self.life.step()
                    board_edited = False

                clock.tick(self.speed)
        finally:
            pygame.quit()