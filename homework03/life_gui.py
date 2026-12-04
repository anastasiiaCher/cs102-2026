import pygame
from life import GameOfLife
from pygame.locals import *
from ui import UI


class GUI(UI):
    def __init__(
        self,
        life: GameOfLife,
        cell_size: int = 10,
        speed: int = 10
    ) -> None:
        super().__init__(life)

        self.cell_size = cell_size
        self.speed = speed

        self.width = self.life.cols * cell_size
        self.height = self.life.rows * cell_size

        self.paused = False

        pygame.init()

        self.screen = pygame.display.set_mode(
            (self.width, self.height)
        )

    def draw_lines(self) -> None:
        for x in range(0, self.width, self.cell_size):
            pygame.draw.line(
                self.screen,
                pygame.Color("black"),
                (x, 0),
                (x, self.height)
            )

        for y in range(0, self.height, self.cell_size):
            pygame.draw.line(
                self.screen,
                pygame.Color("black"),
                (0, y),
                (self.width, y)
            )

    def draw_grid(self) -> None:
        for row in range(self.life.rows):
            for col in range(self.life.cols):

                cell = self.life.curr_generation[row][col]

                color = pygame.Color(
                    "green" if cell else "white"
                )

                pygame.draw.rect(
                    self.screen,
                    color,
                    (
                        col * self.cell_size,
                        row * self.cell_size,
                        self.cell_size,
                        self.cell_size
                    )
                )

    def run(self) -> None:
        clock = pygame.time.Clock()
        running = True

        while running:
            for event in pygame.event.get():

                if event.type == QUIT:
                    running = False

                elif event.type == KEYDOWN:
                    if event.key == K_SPACE:
                        self.paused = not self.paused

                elif event.type == MOUSEBUTTONDOWN:
                    if self.paused and event.button == 1:
                        x, y = event.pos

                        row = y // self.cell_size
                        col = x // self.cell_size

                        if (
                            0 <= row < self.life.rows
                            and 0 <= col < self.life.cols
                        ):
                            self.life.curr_generation[row][col] = (
                                1 - self.life.curr_generation[row][col]
                            )

                            self.life.prev_generation = (
                                self.life.create_grid()
                            )

            if not running:
                break

            if self.paused:
                status = "PAUSED"
            elif self.life.is_max_generations_exceeded:
                status = "LIMIT REACHED"
            elif not self.life.is_changing:
                status = "STABLE"
            else:
                status = "RUNNING"

            pygame.display.set_caption(
                f"Game of Life | {status} | "
                f"Generation: {self.life.generations}"
            )

            self.draw_grid()
            self.draw_lines()

            pygame.display.flip()

            if (
                not self.paused
                and self.life.is_changing
                and not self.life.is_max_generations_exceeded
            ):
                self.life.step()

            clock.tick(self.speed)

        pygame.quit()


if __name__ == "__main__":
    life = GameOfLife((24, 32))
    ui = GUI(life, cell_size=20, speed=5)
    ui.run()
