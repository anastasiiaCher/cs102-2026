import pygame
from life import GameOfLife
from pygame.locals import *
from ui import UI


class GUI(UI):
    def __init__(
        self,
        life: GameOfLife,
        cell_size: int = 10,
        speed: int = 10,
    ) -> None:
        super().__init__(life)
        self.cell_size = cell_size
        self.speed = speed
        self.width = self.life.cols * self.cell_size
        self.height = self.life.rows * self.cell_size
        self.screen = pygame.display.set_mode((self.width, self.height))

    def draw_lines(self) -> None:
        for x in range(0, self.width, self.cell_size):
            pygame.draw.line(
                self.screen,
                pygame.Color("black"),
                (x, 0),
                (x, self.height),
            )
        for y in range(0, self.height, self.cell_size):
            pygame.draw.line(
                self.screen,
                pygame.Color("black"),
                (0, y),
                (self.width, y),
            )

    def draw_grid(self) -> None:
        for i in range(self.life.rows):
            for j in range(self.life.cols):
                if self.life.curr_generation[i][j] == 1:
                    color = pygame.Color("green")
                else:
                    color = pygame.Color("white")
                x = j * self.cell_size
                y = i * self.cell_size
                pygame.draw.rect(
                    self.screen,
                    color,
                    (x, y, self.cell_size, self.cell_size),
                )

    def run(self) -> None:
        pygame.init()
        clock = pygame.time.Clock()
        pygame.display.set_caption("Game of Life")
        paused = False
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == QUIT:
                    running = False
                elif event.type == KEYDOWN and event.key == K_SPACE:
                    paused = not paused
                elif event.type == MOUSEBUTTONDOWN and paused:
                    x, y = event.pos
                    row = y // self.cell_size
                    col = x // self.cell_size
                    grid = self.life.curr_generation
                    grid[row][col] = 1 - grid[row][col]
            exceeded = self.life.is_max_generations_exceeded
            if not paused and self.life.is_changing and not exceeded:
                self.life.step()
            self.draw_grid()
            self.draw_lines()
            if paused:
                pygame.display.set_caption("Game of Life (пауза)")
            else:
                pygame.display.set_caption("Game of Life")
            pygame.display.flip()
            clock.tick(self.speed)
        pygame.quit()


if __name__ == "__main__":
    life = GameOfLife((30, 40), max_generations=1000)
    gui = GUI(life, cell_size=20, speed=10)
    gui.run()
