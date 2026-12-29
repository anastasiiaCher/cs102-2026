import pygame

from life import GameOfLife, Grid
from ui import UI


def draw_grid_lines(screen: pygame.Surface, cell_size: int) -> None:
    width, height = screen.get_size()
    for x in range(0, width, cell_size):
        pygame.draw.line(screen, "black", (x, 0), (x, height))
    for y in range(0, height, cell_size):
        pygame.draw.line(screen, "black", (0, y), (width, y))


def draw_cells(screen: pygame.Surface, grid: Grid, cell_size: int) -> None:
    screen.fill("white")
    for row_index, row in enumerate(grid):
        for col_index, cell in enumerate(row):
            if cell:
                rect = (col_index * cell_size, row_index * cell_size, cell_size, cell_size)
                pygame.draw.rect(screen, "green", rect)


class GUI(UI):
    def __init__(self, life: GameOfLife, cell_size: int = 10, speed: int = 10) -> None:
        super().__init__(life)
        self.cell_size = cell_size
        self.speed = speed
        self.screen: pygame.Surface

    def draw_lines(self) -> None:
        draw_grid_lines(self.screen, self.cell_size)

    def draw_grid(self) -> None:
        draw_cells(self.screen, self.life.curr_generation, self.cell_size)

    def run(self) -> None:
        pygame.init()
        try:
            size = self.life.cols * self.cell_size, self.life.rows * self.cell_size
            self.screen = pygame.display.set_mode(size)
            clock = pygame.time.Clock()
            paused = True
            running = True
            while running:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        running = False
                        break
                    if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                        paused = not paused
                    if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and paused:
                        x, y = event.pos
                        row, col = y // self.cell_size, x // self.cell_size
                        if 0 <= row < self.life.rows and 0 <= col < self.life.cols:
                            self.life.curr_generation[row][col] = 1 - self.life.curr_generation[row][col]
                            self.life.prev_generation = self.life.create_grid()

                if not running:
                    break
                pygame.display.set_caption("Game of Life — paused (Space)" if paused else "Game of Life — running")
                self.draw_grid()
                self.draw_lines()
                pygame.display.flip()
                if not paused:
                    if self.life.is_changing and not self.life.is_max_generations_exceeded:
                        self.life.step()
                    else:
                        paused = True
                clock.tick(self.speed)
        finally:
            pygame.quit()


if __name__ == "__main__":
    GUI(GameOfLife((24, 40)), cell_size=20).run()
