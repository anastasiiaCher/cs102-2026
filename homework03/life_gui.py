"""Графический интерфейс игры Жизнь."""

# pylint: disable=no-member, line-too-long, too-many-instance-attributes
import pygame
from life import GameOfLife
from pygame.locals import (  # pylint: disable=no-name-in-module
    K_SPACE,
    MOUSEBUTTONDOWN,
    QUIT,
)
from ui import UI


class GUI(UI):
    """Графическая версия игры."""

    def __init__(self, life: GameOfLife, cell_size: int = 10, speed: int = 10) -> None:
        super().__init__(life)
        self.cell_size = cell_size
        self.speed = speed
        self.width = life.cols * cell_size
        self.height = life.rows * cell_size
        self.screen = pygame.display.set_mode((self.width, self.height))

    def draw_lines(self) -> None:
        """Отрисовать сетку."""
        for x in range(0, self.width, self.cell_size):
            pygame.draw.line(
                self.screen, pygame.Color("black"), (x, 0), (x, self.height)
            )
        for y in range(0, self.height, self.cell_size):
            pygame.draw.line(
                self.screen, pygame.Color("black"), (0, y), (self.width, y)
            )

    def draw_grid(self) -> None:
        """Отрисовка списка клеток с закрашиванием их в соответствующие цвета."""

        for row in range(self.life.rows):
            for col in range(self.life.cols):

                current_cell = self.life.curr_generation[row][col]

                color = (
                    pygame.Color("green")
                    if current_cell == 1
                    else pygame.Color("white")
                )

                x = col * self.cell_size
                y = row * self.cell_size

                pygame.draw.rect(
                    self.screen, color, (x, y, self.cell_size, self.cell_size)
                )

    def run(self) -> None:
        """Запустить графическую версию игры."""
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
                elif event.type == pygame.KEYDOWN:
                    # Доп
                    if event.key == K_SPACE:
                        paused = not paused
                elif event.type == MOUSEBUTTONDOWN:
                    # Доп
                    if paused:
                        x, y = event.pos
                        col = x // self.cell_size
                        row = y // self.cell_size

                        if 0 <= row < self.life.rows and 0 <= col < self.life.cols:
                            self.life.curr_generation[row][col] = (
                                1 - self.life.curr_generation[row][col]
                            )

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
    game = GameOfLife((24, 80), max_generations=50)
    ui = GUI(game, cell_size=10, speed=10)
    ui.run()
