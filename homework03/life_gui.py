import pygame
from life import GameOfLife
from pygame.locals import *
from ui import UI


class GUI(UI):
    def __init__(self, life: GameOfLife, cell_size: int = 10, speed: int = 10) -> None:
        super().__init__(life)
        self.cell_size = cell_size
        self.speed = speed
        self.width = life.cols * cell_size
        self.height = life.rows * cell_size
        self.screen_size = self.width, self.height
        self.screen = pygame.display.set_mode(self.screen_size)

    def draw_lines(self) -> None:
        for x in range(0, self.width, self.cell_size):
            pygame.draw.line(self.screen, pygame.Color("black"), (x, 0), (x, self.height))
        for y in range(0, self.height, self.cell_size):
            pygame.draw.line(self.screen, pygame.Color("black"), (0, y), (self.width, y))

    def draw_grid(self) -> None:
        for row, cells in enumerate(self.life.curr_generation):
            for col, cell in enumerate(cells):
                color = pygame.Color("green") if cell else pygame.Color("white")
                x = col * self.cell_size + 1
                y = row * self.cell_size + 1
                pygame.draw.rect(self.screen, color, (x, y, self.cell_size - 1, self.cell_size - 1))

    def run(self) -> None:
        pygame.init()
        clock = pygame.time.Clock()
        pygame.display.set_caption("Game of Life")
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
                    col = event.pos[0] // self.cell_size
                    row = event.pos[1] // self.cell_size
                    self.life.curr_generation[row][col] = 1 - self.life.curr_generation[row][col]
                    self.life.prev_generation = self.life.create_grid()

            self.draw_grid()
            self.draw_lines()
            pygame.display.flip()

            if not paused and self.life.is_changing and not self.life.is_max_generations_exceeded:
                self.life.step()
            clock.tick(self.speed)
        pygame.quit()


if __name__ == "__main__":
    life = GameOfLife((24, 80), max_generations=50)
    ui = GUI(life)
    ui.run()
