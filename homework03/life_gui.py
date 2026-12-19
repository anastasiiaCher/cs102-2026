import pygame
from life import GameOfLife
from pygame.locals import *
from ui import UI


class GUI(UI):
    def __init__(self, life: GameOfLife, cell_size: int = 10, speed: int = 10) -> None:
        super().__init__(life)
        self.cell_size = cell_size
        self.speed = speed

    def draw_lines(self) -> None:
        # Copy from previous assignment
        width = self.life.cols * self.cell_size
        height = self.life.rows * self.cell_size
        color = pygame.Color("black")
        for x in range(0, width, self.cell_size):
            pygame.draw.line(self.screen, color, (x, 0), (x, height))
        for y in range(0, height, self.cell_size):
            pygame.draw.line(self.screen, color, (0, y), (width, y))

    def draw_grid(self) -> None:
        # Copy from previous assignment
        for row, cells in enumerate(self.life.curr_generation):
            for col, cell in enumerate(cells):
                color = "green" if cell else "white"
                rectangle = (col * self.cell_size, row * self.cell_size,
                             self.cell_size, self.cell_size)
                pygame.draw.rect(self.screen, pygame.Color(color), rectangle)

    def run(self) -> None:
        # Copy from previous assignment
        pygame.init()
        self.screen = pygame.display.set_mode(
            (self.life.cols * self.cell_size, self.life.rows * self.cell_size)
        )
        pygame.display.set_caption("Game of Life")
        clock = pygame.time.Clock()
        paused = False
        running = True
        try:
            while running:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        running = False
                    elif event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                        paused = not paused
                    elif paused and event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                        x, y = event.pos
                        col, row = x // self.cell_size, y // self.cell_size
                        if 0 <= row < self.life.rows and 0 <= col < self.life.cols:
                            grid = self.life.curr_generation
                            grid[row][col] = 1 - grid[row][col]

                self.draw_grid()
                self.draw_lines()
                pygame.display.flip()
                if running and not paused and self.life.is_changing:
                    if not self.life.is_max_generations_exceeded:
                        self.life.step()
                clock.tick(self.speed)
        finally:
            pygame.quit()


if __name__ == "__main__":
    GUI(GameOfLife((48, 64))).run()
