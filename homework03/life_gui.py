import pygame
from life import GameOfLife
from ui import UI


class GUI(UI):
    def __init__(self, life: GameOfLife, cell_size: int = 10, speed: int = 10) -> None:
        super().__init__(life)
        self.cell_size = cell_size
        self.speed = speed
        self.width = life.cols * cell_size
        self.height = life.rows * cell_size
        self.screen = pygame.display.set_mode((self.width, self.height))

    def draw_lines(self) -> None:
        for x in range(0, self.width, self.cell_size):
            pygame.draw.line(self.screen, pygame.Color("black"), (x, 0), (x, self.height))
        for y in range(0, self.height, self.cell_size):
            pygame.draw.line(self.screen, pygame.Color("black"), (0, y), (self.width, y))

    def draw_grid(self) -> None:
        self.screen.fill(pygame.Color("white"))
        for row, cells in enumerate(self.life.curr_generation):
            for col, alive in enumerate(cells):
                if alive:
                    rect = (col * self.cell_size, row * self.cell_size, self.cell_size, self.cell_size)
                    pygame.draw.rect(self.screen, pygame.Color("green"), rect)

    def run(self) -> None:
        pygame.init()
        pygame.display.set_caption("Game of Life - Space: pause, click: edit")
        clock = pygame.time.Clock()
        paused = False
        try:
            while True:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        return
                    if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                        paused = not paused
                    if paused and event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                        x, y = event.pos
                        row, col = y // self.cell_size, x // self.cell_size
                        if 0 <= row < self.life.rows and 0 <= col < self.life.cols:
                            grid = self.life.curr_generation
                            grid[row][col] = 1 - grid[row][col]

                self.draw_grid()
                self.draw_lines()
                pygame.display.flip()
                if not paused and not self.life.is_max_generations_exceeded:
                    self.life.step()
                    if not self.life.is_changing:
                        paused = True
                clock.tick(self.speed)
        finally:
            pygame.quit()


if __name__ == "__main__":
    GUI(GameOfLife((30, 40)), cell_size=16).run()
