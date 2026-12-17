import pygame
from pygame.locals import K_SPACE, K_k, KEYDOWN, MOUSEBUTTONDOWN, QUIT

from life import GameOfLife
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

        self.screen_size = (self.width, self.height)
        self.screen = pygame.display.set_mode(self.screen_size)
        self.paused = False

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
                x = j * self.cell_size
                y = i * self.cell_size

                if self.life.curr_generation[i][j] == 1:
                    color = pygame.Color("green")
                else:
                    color = pygame.Color("white")

                pygame.draw.rect(
                    self.screen,
                    color,
                    (x, y, self.cell_size, self.cell_size),
                )

    def run(self) -> None:
        pygame.init()
        clock = pygame.time.Clock()
        pygame.display.set_caption("Game of Life")

        running = True

        while running:
            for event in pygame.event.get():
                if event.type == QUIT:
                    running = False

                elif event.type == KEYDOWN:
                    if event.key == K_SPACE:
                        self.paused = not self.paused
                    elif event.key == K_k:
                        running = False

                elif event.type == MOUSEBUTTONDOWN:
                    if self.paused and event.button == 1:
                        x, y = event.pos

                        j = x // self.cell_size
                        i = y // self.cell_size

                        if 0 <= i < self.life.rows and 0 <= j < self.life.cols:
                            self.life.curr_generation[i][j] = (
                                1 - self.life.curr_generation[i][j]
                            )

            self.draw_grid()
            self.draw_lines()
            pygame.display.flip()

            if not self.paused and running:
                reached_limit = self.life.is_max_generations_exceeded
                stopped_changing = not self.life.is_changing

                if reached_limit or stopped_changing:
                    self.paused = True
                else:
                    self.life.step()
            clock.tick(self.speed)

        pygame.quit()


if __name__ == "__main__":
    life = GameOfLife((24, 32), max_generations=200)
    gui = GUI(life, cell_size=20, speed=5)
    gui.run()
