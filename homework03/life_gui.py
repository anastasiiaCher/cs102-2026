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

        pygame.init()

        self.screen_size = self.width, self.height
        self.screen = pygame.display.set_mode(self.screen_size)

    def draw_lines(self) -> None:
        # Copy from previous assignment

        for x in range(0, self.width, self.cell_size):
            pygame.draw.line(self.screen, pygame.Color("black"),
                             (x, 0), (x, self.height))

        for y in range(0, self.height, self.cell_size):
            pygame.draw.line(self.screen, pygame.Color("black"),
                             (0, y), (self.width, y))

    def draw_grid(self) -> None:
        # Copy from previous assignment

        for row in range(self.life.rows):
            for col in range(self.life.cols):

                if self.life.curr_generation[row][col] == 1:
                    color = pygame.Color("green")
                else:
                    color = pygame.Color("white")

                x = col * self.cell_size
                y = row * self.cell_size

                pygame.draw.rect(self.screen, color,
                                 (x, y, self.cell_size, self.cell_size))

    def run(self) -> None:
        # Copy from previous assignment

        clock = pygame.time.Clock()
        pygame.display.set_caption("Game of Life")

        running = True
        paused = not self.life.is_changing

        while running:
            for event in pygame.event.get():

                if event.type == QUIT:
                    running = False

                if event.type == KEYDOWN:
                    if event.key == K_SPACE:
                        paused = not paused

                if event.type == MOUSEBUTTONDOWN:
                    if paused and event.button == 1:
                        x, y = event.pos

                        row = y // self.cell_size
                        col = x // self.cell_size

                        if 0 <= row < self.life.rows and 0 <= col < self.life.cols:

                            if self.life.curr_generation[row][col] == 1:
                                self.life.curr_generation[row][col] = 0
                            else:
                                self.life.curr_generation[row][col] = 1

            self.draw_grid()
            self.draw_lines()

            pygame.display.flip()

            if running and not paused:

                if self.life.is_max_generations_exceeded:
                    paused = True
                else:
                    self.life.step()

                    if not self.life.is_changing:
                        paused = True

            clock.tick(self.speed)

        pygame.quit()