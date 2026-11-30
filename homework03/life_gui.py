import pygame
from pygame.locals import K_SPACE, KEYDOWN, MOUSEBUTTONDOWN, QUIT

from life import GameOfLife
from ui import UI


class GUI(UI):
    def __init__(
        self, life: GameOfLife, cell_size: int = 10, speed: int = 10
    ) -> None:
        super().__init__(life)
        self.cell_size = cell_size
        self.speed = speed
        # Размер окна в пикселях: клеток по ширине/высоте * размер клетки
        self.width = self.life.cols * cell_size
        self.height = self.life.rows * cell_size
        self.screen = pygame.display.set_mode((self.width, self.height))

    def draw_lines(self) -> None:
        # Copy from previous assignment
        for y, row in enumerate(self.life.curr_generation):
            for x, cell in enumerate(row):
                if cell == 1:
                    colour = "green"
                else:
                    colour = "white"
                pygame.draw.rect(
                    self.screen,
                    pygame.Color(colour),
                    pygame.Rect(
                        x * self.cell_size,
                        y * self.cell_size,
                        self.cell_size,
                        self.cell_size,
                    ),
                )

    def draw_grid(self) -> None:
        # Copy from previous assignment
        for y, row in enumerate(self.life.curr_generation):
            for x, cell in enumerate(row):
                if cell == 1:
                    colour = "green"
                else:
                    colour = "white"
                pygame.draw.rect(
                    self.screen,
                    pygame.Color(colour),
                    pygame.Rect(
                        x * self.cell_size,
                        y * self.cell_size,
                        self.cell_size,
                        self.cell_size,
                    ),
                )

    def run(self) -> None:
        # Copy from previous assignment
        pygame.init()
        clock = pygame.time.Clock()
        pygame.display.set_caption("Game of Life (пробел - пауза)")
        self.screen.fill(pygame.Color("white"))

        paused = False
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == QUIT:
                    running = False
                elif event.type == KEYDOWN and event.key == K_SPACE:
                    paused = not paused
                elif event.type == MOUSEBUTTONDOWN and paused:
                    row = event.pos[1] // self.cell_size
                    col = event.pos[0] // self.cell_size
                    cell = self.life.curr_generation[row][col]
                    self.life.curr_generation[row][col] = 1 - cell

            self.draw_grid()
            self.draw_lines()
            pygame.display.flip()

            if not paused:
                self.life.step()
                if (
                    self.life.is_max_generations_exceeded
                    or not self.life.is_changing
                ):
                    running = False
            clock.tick(self.speed)
        pygame.quit()
