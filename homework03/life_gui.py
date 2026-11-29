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
        self.screen = pygame.display.set_mode((self.width, self.height))

    def draw_lines(self) -> None:
        # Copy from previous assignment
        for x in range(0, self.width, self.cell_size):
            pygame.draw.line(
                self.screen, pygame.Color("black"), (x, 0), (x, self.height)
            )
        for y in range(0, self.height, self.cell_size):
            pygame.draw.line(
                self.screen, pygame.Color("black"), (0, y), (self.width, y)
            )

    def draw_grid(self) -> None:
        # Copy from previous assignment
        for i in range(self.life.rows):
            for j in range(self.life.cols):
                cell = self.life.curr_generation[i][j]
                if cell == 1:
                    color = pygame.Color("green")
                else:
                    color = pygame.Color("white")
                x = j * self.cell_size
                y = i * self.cell_size
                rect = x, y, self.cell_size, self.cell_size
                pygame.draw.rect(self.screen, color, rect)

    def run(self) -> None:
        # Copy from previous assignment

        pygame.init()
        clock = pygame.time.Clock()
        pygame.display.set_caption("Game of Life")
        self.screen.fill(pygame.Color("white"))

        running = True
        paused = False

        while running:
            for event in pygame.event.get():
                if event.type == QUIT:
                    running = False
                if event.type == KEYDOWN and event.key == K_SPACE:
                    paused = not paused
                if event.type == MOUSEBUTTONDOWN and paused:
                    x, y = event.pos
                    col = x // self.cell_size
                    row = y // self.cell_size
                    if self.life.curr_generation[row][col] == 0:
                        self.life.curr_generation[row][col] = 1
                    else:
                        self.life.curr_generation[row][col] = 0
            self.draw_grid()
            self.draw_lines()
            if (
                not paused
                and self.life.is_changing
                and not self.life.is_max_generations_exceeded
            ):
                self.life.step()

            pygame.display.flip()
            clock.tick(self.speed)

        pygame.quit()


if __name__ == "__main__":
    life = GameOfLife((20, 20))
    gui = GUI(life)
    gui.run()
=======

    def draw_lines(self) -> None:
        # Copy from previous assignment
        pass

    def draw_grid(self) -> None:
        # Copy from previous assignment
        pass

    def run(self) -> None:
        # Copy from previous assignment
        pass

