import pygame
from pygame.locals import QUIT, KEYDOWN, K_SPACE, MOUSEBUTTONDOWN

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

        self.width = life.cols * cell_size
        self.height = life.rows * cell_size
        self.screen_size = (self.width, self.height)
        self.screen: pygame.Surface

    def draw_lines(self) -> None:
        """Отрисовать сетку."""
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
        """Отрисовать клетки."""
        for i in range(self.life.rows):
            for j in range(self.life.cols):
                if self.life.curr_generation[i][j] == 1:
                    color = pygame.Color("green")
                else:
                    color = pygame.Color("white")

                rect = pygame.Rect(
                    j * self.cell_size + 1,
                    i * self.cell_size + 1,
                    self.cell_size - 1,
                    self.cell_size - 1,
                )
                pygame.draw.rect(self.screen, color, rect)

    def run(self) -> None:
        """Запустить игру."""
        pygame.init()

        self.screen = pygame.display.set_mode(self.screen_size)
        clock = pygame.time.Clock()
        pygame.display.set_caption("Game of Life")

        running = True
        paused = False

        while running:
            for event in pygame.event.get():
                if event.type == QUIT:
                    running = False

                elif event.type == KEYDOWN:
                    if event.key == K_SPACE:
                        paused = not paused

                elif event.type == MOUSEBUTTONDOWN and paused:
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

            if not paused:
                if (
                        self.life.is_changing
                        and not self.life.is_max_generations_exceeded
                ):
                    self.life.step()

            clock.tick(self.speed)

        pygame.quit()


if __name__ == "__main__":
    life = GameOfLife((24, 32))
    gui = GUI(life, cell_size=20)
    gui.run()
