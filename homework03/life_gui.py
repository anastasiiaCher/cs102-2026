import pygame
from life import GameOfLife, Grid
from pygame.locals import (  # pylint: disable=no-name-in-module
    K_ESCAPE,
    K_SPACE,
    KEYDOWN,
    MOUSEBUTTONDOWN,
    QUIT,
)
from ui import UI


def draw_cells(screen: pygame.Surface, grid: Grid, cell_size: int) -> None:
    screen.fill("white")
    for row, cells in enumerate(grid):
        for col, cell in enumerate(cells):
            if cell:
                rect = (col * cell_size, row * cell_size, cell_size, cell_size)
                pygame.draw.rect(screen, "green", rect)


def draw_grid_lines(screen: pygame.Surface, cell_size: int) -> None:
    width, height = screen.get_size()
    for x in range(0, width, cell_size):
        pygame.draw.line(screen, "black", (x, 0), (x, height - 1))
    for y in range(0, height, cell_size):
        pygame.draw.line(screen, "black", (0, y), (width - 1, y))


class GUI(UI):
    screen: pygame.Surface

    def __init__(self, life: GameOfLife, cell_size: int = 10, speed: int = 10) -> None:
        super().__init__(life)
        self.cell_size = cell_size
        self.speed = speed
        self.paused = False
        self.edited = False

    def draw_lines(self) -> None:
        draw_grid_lines(self.screen, self.cell_size)

    def draw_grid(self) -> None:
        draw_cells(self.screen, self.life.curr_generation, self.cell_size)

    def toggle_cell(self, position: tuple[int, int]) -> None:
        x, y = position
        row, col = y // self.cell_size, x // self.cell_size
        if self.paused and 0 <= row < self.life.rows and 0 <= col < self.life.cols:
            cells = self.life.curr_generation[row]
            cells[col] = 1 - cells[col]
            self.edited = True

    def run(self) -> None:
        pygame.display.init()
        try:
            size = (self.life.cols * self.cell_size, self.life.rows * self.cell_size)
            self.screen = pygame.display.set_mode(size)
            clock = pygame.time.Clock()

            while True:
                for event in pygame.event.get():
                    if event.type == QUIT:
                        return
                    if event.type == KEYDOWN:
                        if event.key == K_ESCAPE:
                            return
                        if event.key == K_SPACE:
                            self.paused = not self.paused
                    if event.type == MOUSEBUTTONDOWN and event.button == 1:
                        self.toggle_cell(event.pos)

                changing = self.life.is_changing or self.edited
                stopped = self.life.is_max_generations_exceeded or not changing
                status = "Paused" if self.paused else "Stopped" if stopped else "Running"
                pygame.display.set_caption(f"Game of Life | {status} | Space: pause | Click: edit")
                self.draw_grid()
                self.draw_lines()
                pygame.display.flip()

                if not self.paused and not stopped:
                    self.life.step()
                    self.edited = False
                clock.tick(self.speed)
        finally:
            pygame.display.quit()


if __name__ == "__main__":
    GUI(GameOfLife((24, 32)), cell_size=20).run()
