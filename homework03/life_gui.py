import pygame
from pygame.locals import *

from life import GameOfLife
from ui import UI


class GUI(UI):
    def __init__(self, life: GameOfLife, cell_size: int = 10, speed: int = 10) -> None:
        super().__init__(life)
        self.cell_size = cell_size
        self.speed = speed
        self.width = self.life.cols * self.cell_size
        self.height = self.life.rows * self.cell_size
        self.screen = pygame.display.set_mode((self.width, self.height))

    def draw_lines(self) -> None:
        for x in range(0, self.width, self.cell_size):
            pygame.draw.line(
                self.screen, pygame.Color("black"), (x, 0), (x, self.height)
            )
        for y in range(0, self.height, self.cell_size):
            pygame.draw.line(
                self.screen, pygame.Color("black"), (0, y), (self.width, y)
            )

    def draw_grid(self) -> None:
        for r in range(self.life.rows):
            for c in range(self.life.cols):
                color = (
                    pygame.Color("green")
                    if self.life.curr_generation[r][c] == 1
                    else pygame.Color("white")
                )
                rect = (
                    c * self.cell_size,
                    r * self.cell_size,
                    self.cell_size,
                    self.cell_size,
                )
                pygame.draw.rect(self.screen, color, rect)

    def run(self) -> None:
        pygame.init()
        pygame.display.set_caption("Game of Life")
        clock = pygame.time.Clock()

        running = True
        paused = False

        while running:
            for event in pygame.event.get():
                if event.type == QUIT:
                    running = False
                elif event.type == KEYDOWN and event.key in (K_SPACE, K_p):
                    paused = not paused
                elif event.type == MOUSEBUTTONDOWN and event.button == 1 and paused:
                    mouse_x, mouse_y = event.pos
                    col = mouse_x // self.cell_size
                    row = mouse_y // self.cell_size
                    if 0 <= row < self.life.rows and 0 <= col < self.life.cols:
                        curr = self.life.curr_generation[row][col]
                        self.life.curr_generation[row][col] = 0 if curr == 1 else 1

            self.screen.fill(pygame.Color("white"))
            self.draw_grid()
            self.draw_lines()
            pygame.display.flip()

            if (
                not paused
                and self.life.is_changing
                and not self.life.is_max_generations_exceeded
            ):
                self.life.step()

            clock.tick(self.speed)

        pygame.quit()


if __name__ == "__main__":
    game = GameOfLife((24, 32), randomize=True, max_generations=100)
    gui = GUI(game, cell_size=20, speed=10)
    gui.run()
