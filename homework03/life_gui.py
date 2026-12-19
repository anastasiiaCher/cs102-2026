import pygame
from pygame.locals import *

from life import GameOfLife
from ui import UI


class GUI(UI):
    def __init__(
        self, life: GameOfLife, cell_size: int = 10, speed: int = 10
    ) -> None:
        super().__init__(life)
        self.cell_size = cell_size
        self.speed = speed
        self.screen: pygame.Surface

    def draw_lines(self) -> None:
        """Отобразить сетку."""
        width = self.life.cols * self.cell_size
        height = self.life.rows * self.cell_size

        for x in range(0, width, self.cell_size):
            pygame.draw.line(self.screen, (0, 0, 0), (x, 0), (x, height))

        for y in range(0, height, self.cell_size):
            pygame.draw.line(self.screen, (0, 0, 0), (0, y), (width, y))

    def draw_grid(self) -> None:
        """Отобразить состояние клеток."""
        for row in range(self.life.rows):
            for col in range(self.life.cols):
                if self.life.curr_generation[row][col] == 1:
                    color = (0, 255, 0)
                else:
                    color = (255, 255, 255)

                pygame.draw.rect(
                    self.screen,
                    color,
                    (
                        col * self.cell_size,
                        row * self.cell_size,
                        self.cell_size,
                        self.cell_size,
                    ),
                )

    def run(self) -> None:
        pygame.init()
        clock = pygame.time.Clock()

        pygame.display.set_caption("Game of Life")

        width = self.life.cols * self.cell_size
        height = self.life.rows * self.cell_size

        self.screen = pygame.display.set_mode((width, height))

        running = True
        paused = False

        while running:
            for event in pygame.event.get():
                if event.type == QUIT:
                    running = False

                if event.type == KEYDOWN:
                    if event.key == K_SPACE:
                        paused = not paused
                    elif event.key == K_UP:
                        self.speed = min(self.speed + 5, 60)
                    elif event.key == K_DOWN:
                        self.speed = max(self.speed - 5, 1)

                if event.type == MOUSEBUTTONDOWN and paused:
                    if event.button == 1:
                        x, y = event.pos
                        col = x // self.cell_size
                        row = y // self.cell_size

                        if (
                            0 <= row < self.life.rows
                            and 0 <= col < self.life.cols
                        ):
                            current_value = self.life.curr_generation[row][col]
                            self.life.curr_generation[row][col] = (
                                1 - current_value
                            )

            self.screen.fill(pygame.Color("white"))

            self.draw_grid()
            self.draw_lines()

            if not paused:
                self.life.step()

            pygame.display.flip()
            clock.tick(self.speed)

        pygame.quit()


if __name__ == "__main__":
    life = GameOfLife((20, 30))
    game = GUI(life)
    game.run()
