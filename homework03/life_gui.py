import pygame
from life import GameOfLife

# Константы pygame загружаются из C-расширения, pylint их не видит.
from pygame.locals import (  # pylint: disable=no-name-in-module
    K_ESCAPE,
    K_SPACE,
    KEYDOWN,
    MOUSEBUTTONDOWN,
    QUIT,
)
from ui import UI


class GUI(UI):
    def __init__(self, life: GameOfLife, cell_size: int = 10, speed: int = 10) -> None:
        super().__init__(life)
        self.cell_size = cell_size
        self.speed = speed
        self.width = life.cols * cell_size
        self.height = life.rows * cell_size
        self.screen = pygame.display.set_mode((self.width, self.height))
        self.paused = not self.life.is_changing

    def draw_lines(self) -> None:
        for x in range(0, self.width, self.cell_size):
            pygame.draw.line(self.screen, pygame.Color("black"), (x, 0), (x, self.height))
        for y in range(0, self.height, self.cell_size):
            pygame.draw.line(self.screen, pygame.Color("black"), (0, y), (self.width, y))

    def draw_grid(self) -> None:
        for row in range(self.life.rows):
            for col in range(self.life.cols):
                cell = self.life.curr_generation[row][col]
                color = pygame.Color("green" if cell else "white")
                rect = (col * self.cell_size, row * self.cell_size, self.cell_size, self.cell_size)
                pygame.draw.rect(self.screen, color, rect)

    def toggle_cell(self, x: int, y: int) -> None:
        """По координатам мыши найти клетку и поменять ее состояние."""
        row = y // self.cell_size
        col = x // self.cell_size
        if 0 <= row < self.life.rows and 0 <= col < self.life.cols:
            cell = self.life.curr_generation[row][col]
            self.life.curr_generation[row][col] = 1 - cell

    def run(self) -> None:
        pygame.display.init()
        clock = pygame.time.Clock()
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == QUIT:
                    running = False
                elif event.type == KEYDOWN:
                    if event.key == K_ESCAPE:
                        running = False
                    elif event.key == K_SPACE:
                        self.paused = not self.paused
                elif event.type == MOUSEBUTTONDOWN and event.button == 1 and self.paused:
                    self.toggle_cell(*event.pos)

            if not running:
                break

            if self.life.is_max_generations_exceeded:
                self.paused = True

            status = "Paused" if self.paused else "Running"
            caption = f"Life | {status} | Generation {self.life.generations}"
            pygame.display.set_caption(caption + " | Space, click, Esc")
            self.draw_grid()
            self.draw_lines()
            pygame.display.flip()

            if not self.paused:
                self.life.step()
                if not self.life.is_changing:
                    self.paused = True
            clock.tick(self.speed)
        pygame.display.quit()


if __name__ == "__main__":
    game = GameOfLife((30, 40), max_generations=1000)
    GUI(game, cell_size=20, speed=5).run()
