import pygame

from life import GameOfLife
from ui import UI


class GUI(UI):
    def __init__(
        self, life: GameOfLife, cell_size: int = 10, speed: int = 10
    ) -> None:
        super().__init__(life)
        self.cell_size = cell_size
        self.speed = speed

        self.width = self.life.cols * self.cell_size
        self.height = self.life.rows * self.cell_size

        self.screen = None
        self.paused = False

    def draw_lines(self) -> None:
        """Отрисовать линии сетки."""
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
        """Отобразить состояние клеток."""
        self.screen.fill(pygame.Color("white"))

        for row in range(self.life.rows):
            for col in range(self.life.cols):
                if self.life.curr_generation[row][col] == 1:
                    pygame.draw.rect(
                        self.screen,
                        pygame.Color("black"),
                        (
                            col * self.cell_size,
                            row * self.cell_size,
                            self.cell_size,
                            self.cell_size,
                        ),
                    )

        self.draw_lines()

    def run(self) -> None:
        """Запустить графическую версию игры."""
        pygame.init()

        self.screen = pygame.display.set_mode(
            (self.width, self.height)
        )
        pygame.display.set_caption("Game of Life")

        clock = pygame.time.Clock()
        running = True

        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        running = False

                    elif event.key == pygame.K_SPACE:
                        self.paused = not self.paused

                elif (
                    event.type == pygame.MOUSEBUTTONDOWN
                    and event.button == 1
                    and self.paused
                ):
                    x, y = event.pos

                    col = x // self.cell_size
                    row = y // self.cell_size

                    if (
                        row < self.life.rows
                        and col < self.life.cols
                    ):
                        self.life.curr_generation[row][col] = (
                            1 - self.life.curr_generation[row][col]
                        )

            if (
                not self.paused
                and not self.life.is_max_generations_exceeded
                and self.life.is_changing
            ):
                self.life.step()

            self.draw_grid()

            if self.paused:
                pygame.display.set_caption(
                    "Game of Life - Paused"
                )
            else:
                pygame.display.set_caption("Game of Life")

            pygame.display.flip()
            clock.tick(self.speed)

        pygame.quit()