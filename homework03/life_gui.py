import pathlib

import pygame
from pygame.locals import *  # noqa: F401,F403

from life import GameOfLife
from ui import UI


class GUI(UI):
    """Графический интерфейс.

    Пробел — пауза/продолжить, клик мышью на паузе — инвертировать клетку,
    s — сохранить в life_save.txt, Esc — выход.
    """

    SAVE_FILE = pathlib.Path("life_save.txt")

    def __init__(self, life: GameOfLife, cell_size: int = 10, speed: int = 10) -> None:
        super().__init__(life)
        self.cell_size = cell_size
        self.speed = speed
        self.width = self.life.cols * cell_size
        self.height = self.life.rows * cell_size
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
        """Отрисовать клетки текущего поколения."""
        for i, row in enumerate(self.life.curr_generation):
            for j, value in enumerate(row):
                color = pygame.Color("green") if value else pygame.Color("white")
                rect = pygame.Rect(
                    j * self.cell_size,
                    i * self.cell_size,
                    self.cell_size,
                    self.cell_size,
                )
                pygame.draw.rect(self.screen, color, rect)

    def run(self) -> None:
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
                elif event.type == KEYDOWN:
                    if event.key == K_SPACE:
                        paused = not paused
                    elif event.key == K_s:
                        self.life.save(self.SAVE_FILE)
                    elif event.key == K_ESCAPE:
                        running = False
                elif event.type == MOUSEBUTTONDOWN and paused and event.button == 1:
                    x, y = event.pos
                    self.life.toggle_cell(y // self.cell_size, x // self.cell_size)

            self.draw_grid()
            self.draw_lines()
            pygame.display.set_caption("Game of Life" + (" [PAUSE]" if paused else ""))
            pygame.display.flip()

            if not paused:
                self.life.step()
                if self.life.is_max_generations_exceeded or not self.life.is_changing:
                    running = False
            clock.tick(self.speed)
        pygame.quit()


if __name__ == "__main__":
    life = GameOfLife((24, 80), max_generations=500)
    GUI(life, cell_size=10, speed=10).run()
