import pygame
from life import GameOfLife
from pygame.locals import *
from ui import UI


class GUI(UI):
    def __init__(self, life: GameOfLife, cell_size: int = 10, speed: int = 10) -> None:
        super().__init__(life)
        self.cell_size = cell_size
        self.speed = speed
        self.screen_size = life.cols * cell_size, life.rows * cell_size
        self.screen = pygame.display.set_mode(self.screen_size)
        self.paused = False

    def draw_lines(self) -> None:
        for x in range(0, self.screen_size[0], self.cell_size):
            pygame.draw.line(
                self.screen, pygame.Color("black"), (x, 0), (x, self.screen_size[1])
            )
        for y in range(0, self.screen_size[1], self.cell_size):
            pygame.draw.line(
                self.screen, pygame.Color("black"), (0, y), (self.screen_size[0], y)
            )

    def draw_grid(self) -> None:
        for r in range(self.life.rows):
            for c in range(self.life.cols):
                color = (
                    pygame.Color("green")
                    if self.life.curr_generation[r][c]
                    else pygame.Color("white")
                )
                rect = (
                    c * self.cell_size,
                    r * self.cell_size,
                    self.cell_size,
                    self.cell_size,
                )
                pygame.draw.rect(self.screen, color, rect)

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
                        self.paused = not self.paused  # Пауза по пробелу
                elif event.type == MOUSEBUTTONDOWN and self.paused:
                    # Изменение клеток мышью на паузе
                    x, y = event.pos
                    c, r = x // self.cell_size, y // self.cell_size
                    if 0 <= r < self.life.rows and 0 <= c < self.life.cols:
                        self.life.curr_generation[r][c] = (
                            1 - self.life.curr_generation[r][c]
                        )

            if not self.paused:
                self.life.step()
                # Останавливаем игру, если достигнут лимит или всё замерло
                if not self.life.is_changing or self.life.is_max_generations_exceeded:
                    running = False

            self.screen.fill(pygame.Color("white"))
            self.draw_grid()
            self.draw_lines()
            pygame.display.flip()
            clock.tick(self.speed)

        pygame.quit()
