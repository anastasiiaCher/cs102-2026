import pygame
from life import GameOfLife
from pygame.locals import *
from ui import UI


class GUI(UI):
    def __init__(self, life: GameOfLife, cell_size: int = 10, speed: int = 10) -> None:
        super().__init__(life)
        self.cell_size = cell_size
        self.speed = speed
        self.width = self.life.cols * self.cell_size
        self.height = self.life.rows * self.cell_size
        self.screen_size = self.width, self.height
        self.screen = pygame.display.set_mode(self.screen_size)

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
        for row in range(self.life.rows):
            for col in range(self.life.cols):
                color = (
                    pygame.Color("green")
                    if self.life.curr_generation[row][col] == 1
                    else pygame.Color("white")
                )
                x = col * self.cell_size
                y = row * self.cell_size
                pygame.draw.rect(
                    self.screen,
                    color,
                    (x, y, self.cell_size, self.cell_size),
                )

    def run(self) -> None:
        pygame.init()
        clock = pygame.time.Clock()
        pygame.display.set_caption("Game of Life")
        self.screen.fill(pygame.Color("white"))

        paused = False
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == QUIT:
                    running = False
                elif event.type == KEYDOWN and event.key == K_SPACE:
                    paused = not paused
                elif event.type == MOUSEBUTTONDOWN and event.button == 1:
                    if paused:
                        x, y = event.pos
                        col = x // self.cell_size
                        row = y // self.cell_size
                        if 0 <= row < self.life.rows and 0 <= col < self.life.cols:
                            self.life.curr_generation[row][col] ^= 1

            self.draw_grid()
            self.draw_lines()
            pygame.display.flip()

            if not paused:
                if self.life.is_max_generations_exceeded:
                    running = False
                else:
                    self.life.step()

            clock.tick(self.speed)
        pygame.quit()


if __name__ == "__main__":
    life = GameOfLife((48, 64), max_generations=500)
    ui = GUI(life, cell_size=10, speed=10)
    ui.run()
