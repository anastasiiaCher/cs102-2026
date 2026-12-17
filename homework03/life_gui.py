from pathlib import Path

import pygame
from life import GameOfLife, Grid
from ui import UI


def draw_cells(screen: pygame.Surface, grid: Grid, cell_size: int) -> None:
    screen.fill(pygame.Color("white"))
    green = pygame.Color("green")
    for row_index, row in enumerate(grid):
        for col_index, alive in enumerate(row):
            if alive:
                rectangle = (col_index * cell_size, row_index * cell_size, cell_size, cell_size)
                pygame.draw.rect(screen, green, rectangle)


def draw_grid_lines(screen: pygame.Surface, cell_size: int) -> None:
    width, height = screen.get_size()
    black = pygame.Color("black")
    for x in range(0, width, cell_size):
        pygame.draw.line(screen, black, (x, 0), (x, height - 1))
    for y in range(0, height, cell_size):
        pygame.draw.line(screen, black, (0, y), (width - 1, y))


class GUI(UI):
    def __init__(self, life: GameOfLife, cell_size: int = 10, speed: int = 10) -> None:
        super().__init__(life)
        self.cell_size = cell_size
        self.speed = speed
        self.screen_size = life.cols * cell_size, life.rows * cell_size
        self.paused = False
        self._edited = False
        self.screen: pygame.Surface

    def draw_lines(self) -> None:
        draw_grid_lines(self.screen, self.cell_size)

    def draw_grid(self) -> None:
        draw_cells(self.screen, self.life.curr_generation, self.cell_size)

    def toggle_cell(self, position: tuple[int, int]) -> None:
        """Переключить клетку под курсором, пока игра на паузе."""
        if not self.paused:
            return

        x, y = position
        row, col = y // self.cell_size, x // self.cell_size
        if 0 <= row < self.life.rows and 0 <= col < self.life.cols:
            grid = self.life.curr_generation
            grid[row][col] = 1 - grid[row][col]
            self._edited = True

    def run(self) -> None:
        pygame.init()
        try:
            self.screen = pygame.display.set_mode(self.screen_size)
            clock = pygame.time.Clock()
            while True:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        return
                    if event.type == pygame.KEYDOWN:
                        if event.key in (pygame.K_ESCAPE, pygame.K_q):
                            return
                        if event.key == pygame.K_SPACE:
                            self.paused = not self.paused
                    if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                        self.toggle_cell(event.pos)

                if self.life.is_max_generations_exceeded:
                    state = "limit reached"
                elif self.paused:
                    state = "paused"
                elif self._edited or self.life.is_changing:
                    state = "running"
                else:
                    state = "stable"
                pygame.display.set_caption(f"Game of Life | {state} | Space: pause, click: edit, Esc: quit")
                self.draw_grid()
                self.draw_lines()
                pygame.display.flip()
                if state == "running":
                    self.life.step()
                    self._edited = False
                clock.tick(self.speed)
        finally:
            pygame.quit()


if __name__ == "__main__":
    life = GameOfLife.from_file(Path(__file__).with_name("glider.txt"))
    GUI(life, cell_size=64, speed=4).run()
