import pygame
from pygame.locals import *

from life import GameOfLife
from ui import UI


class GUI(UI):
    def __init__(self, life: GameOfLife, cell_size: int = 10, speed: int = 10) -> None:
        super().__init__(life)
        self.cell_size = cell_size
        self.speed = speed
        self.width = life.cols * cell_size
        self.height = life.rows * cell_size
        self.screen = pygame.display.set_mode((self.width, self.height))

    def draw_lines(self) -> None:
        for x in range(0, self.width, self.cell_size):
            pygame.draw.line(self.screen, "lightgray", (x, 0), (x, self.height))
        for y in range(0, self.height, self.cell_size):
            pygame.draw.line(self.screen, "lightgray", (0, y), (self.width, y))

    def draw_grid(self) -> None:
        self.screen.fill("white")
        size = self.cell_size
        for i, row in enumerate(self.life.curr_generation):
            for j, alive in enumerate(row):
                if alive:
                    pygame.draw.rect(self.screen, "green", (j * size, i * size, size, size))

    def run(self) -> None:
        clock = pygame.time.Clock()
        paused = False
        edited = False
        try:
            while True:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        return
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_ESCAPE:
                            return
                        if event.key == pygame.K_SPACE:
                            paused = not paused
                    if paused and event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                        x, y = event.pos
                        if 0 <= x < self.width and 0 <= y < self.height:
                            self.life.curr_generation[y // self.cell_size][x // self.cell_size] ^= 1
                            edited = True

                pygame.display.set_caption(
                    "Paused | Click to edit | Space to resume" if paused else "Life | Space to pause"
                )
                self.draw_grid()
                self.draw_lines()
                pygame.display.flip()
                clock.tick(self.speed)
                if not paused:
                    if self.life.is_max_generations_exceeded or (not edited and not self.life.is_changing):
                        return
                    self.life.step()
                    edited = False
        finally:
            pygame.quit()


if __name__ == "__main__":
    GUI(GameOfLife((30, 45)), cell_size=20).run()
