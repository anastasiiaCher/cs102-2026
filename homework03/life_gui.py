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
        pygame.init()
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
        self.screen.fill(pygame.Color("white"))
        for i in range(self.life.rows):
            for j in range(self.life.cols):
                color = "green" if self.life.curr_generation[i][j] == 1 else "white"
                rect = (
                    j * self.cell_size,
                    i * self.cell_size,
                    self.cell_size,
                    self.cell_size,
                )
                pygame.draw.rect(self.screen, pygame.Color(color), rect)

    def run(self) -> None:
        clock = pygame.time.Clock()
        pygame.display.set_caption("Game of Life")
        running = True
        paused = False
        edited = False

        while running:
            for event in pygame.event.get():
                if event.type == QUIT:
                    running = False
                elif event.type == KEYDOWN and event.key == K_SPACE:
                    paused = not paused
                elif event.type == MOUSEBUTTONDOWN and event.button == 1 and paused:
                    x, y = event.pos
                    row = y // self.cell_size
                    col = x // self.cell_size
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
                and (edited or self.life.is_changing)
                and not self.life.is_max_generations_exceeded
            ):
                self.life.step()
                edited = False
            clock.tick(self.speed)

        pygame.quit()


if __name__ == "__main__":
    life = GameOfLife((24, 32))
    GUI(life, cell_size=20).run()
