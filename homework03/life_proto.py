import pygame
from life import GameOfLife as Life
from life import Grid


class GameOfLife(Life):
    def __init__(self, width: int = 640, height: int = 480, cell_size: int = 10, speed: int = 10) -> None:
        self.width = width
        self.height = height
        self.cell_size = cell_size
        self.speed = speed
        self.screen_size = width, height
        self.cell_width = width // cell_size
        self.cell_height = height // cell_size
        super().__init__((self.cell_height, self.cell_width))
        self.screen = pygame.display.set_mode(self.screen_size)

    @property
    def grid(self) -> Grid:
        return self.curr_generation

    @grid.setter
    def grid(self, value: Grid) -> None:
        self.curr_generation = value

    def draw_lines(self) -> None:
        for x in range(0, self.width, self.cell_size):
            pygame.draw.line(self.screen, "black", (x, 0), (x, self.height))
        for y in range(0, self.height, self.cell_size):
            pygame.draw.line(self.screen, "black", (0, y), (self.width, y))

    def draw_grid(self) -> None:
        self.screen.fill("white")
        size = self.cell_size
        for row, cells in enumerate(self.grid):
            for col, alive in enumerate(cells):
                if alive:
                    pygame.draw.rect(self.screen, "green", (col * size, row * size, size, size))

    def run(self) -> None:
        pygame.init()
        pygame.display.set_caption("Игра «Жизнь»")
        clock = pygame.time.Clock()
        try:
            while True:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        return
                self.draw_grid()
                self.draw_lines()
                pygame.display.flip()
                clock.tick(self.speed)
                self.step()
        finally:
            pygame.quit()


if __name__ == "__main__":
    GameOfLife(320, 240, 20).run()
