import pygame
from life import GameOfLife
from pygame.locals import *
from ui import UI


class GUI(UI):
    def __init__(self, life: GameOfLife, cell_size: int = 10, speed: int = 10) -> None:
        super().__init__(life)

    def draw_lines(self) -> None:
        # Copy from previous assignment
        black = pygame.Color("black")

        for x in range(0, self.width, self.cell_size):
            pygame.draw.line(self.screen, black, (x, 0), (x, self.height - 1))

        for y in range(0, self.height, self.cell_size):
            pygame.draw.line(self.screen, black, (0, y), (self.width - 1, y))

    def draw_grid(self) -> None:
        # Copy from previous assignment
        green = pygame.Color("green")
        white = pygame.Color("white")

        for row_index, row in enumerate(self.life.curr_generation):
            for col_index, cell in enumerate(row):
                x = col_index * self.cell_size
                y = row_index * self.cell_size
                color = green if cell == 1 else white

                pygame.draw.rect(
                    self.screen,
                    color,
                    (x, y, self.cell_size, self.cell_size),
                )

    def run(self) -> None:
        # Copy from previous assignment
        pygame.init()
        self.cell_size = 10
        self.width = self.life.cols * self.cell_size
        self.height = self.life.rows * self.cell_size
        self.screen = pygame.display.set_mode((self.width, self.height))
        pygame.display.set_caption("Game of Life")
        clock = pygame.time.Clock()

        running = True
        paused = False
        edited = False

        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

                elif event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                    paused = not paused
                    title = "Game of Life — пауза" if paused else "Game of Life"
                    pygame.display.set_caption(title)

                elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and paused:
                    x, y = event.pos
                    row = y // self.cell_size
                    col = x // self.cell_size

                    if 0 <= row < self.life.rows and 0 <= col < self.life.cols:
                        grid = self.life.curr_generation
                        grid[row][col] = 1 - grid[row][col]
                        edited = True

            if not running:
                break

            self.draw_grid()
            self.draw_lines()
            pygame.display.flip()

            if (
                not paused
                and not self.life.is_max_generations_exceeded
                and (edited or self.life.is_changing)
            ):
                self.life.step()
                edited = False

            clock.tick(10)

        pygame.quit()
