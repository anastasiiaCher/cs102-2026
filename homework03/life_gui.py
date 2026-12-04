import pygame
from life import GameOfLife
from pygame.locals import *
from ui import UI


class GUI(UI):
    def __init__(self, life: GameOfLife, cell_size: int = 10, speed: int = 10) -> None:
        super().__init__(life)
        self.cell_size = cell_size
        self.speed = speed
        self.width = self.life.cols * cell_size
        self.height = self.life.rows * cell_size
        self.screen_size = self.width, self.height
        self.screen = pygame.display.set_mode(self.screen_size)
        self.paused = False

    def draw_lines(self) -> None:
        for x in range(0, self.width, self.cell_size):
            pygame.draw.line(self.screen, pygame.Color("black"), (x, 0), (x, self.height))
        for y in range(0, self.height, self.cell_size):
            pygame.draw.line(self.screen, pygame.Color("black"), (0, y), (self.width, y))

    def draw_grid(self) -> None:
        for row in range(self.life.rows):
            for col in range(self.life.cols):
                color = "green" if self.life.curr_generation[row][col] else "white"
                pygame.draw.rect(
                    self.screen,
                    pygame.Color(color),
                    (col * self.cell_size, row * self.cell_size, self.cell_size, self.cell_size),
                )

    def run(self) -> None:
        pygame.init()
        clock = pygame.time.Clock()
        pygame.display.set_caption("Game of Life")
        self.screen.fill(pygame.Color("white"))
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == QUIT:
                    running = False
                elif event.type == KEYDOWN:
                    if event.key == K_SPACE:          # пауза / продолжить
                        self.paused = not self.paused
                    elif event.key == K_ESCAPE:       # выход
                        running = False
                elif event.type == MOUSEBUTTONDOWN and self.paused:
                    # на паузе клик меняет состояние клетки
                    x, y = event.pos
                    col, row = x // self.cell_size, y // self.cell_size
                    if 0 <= row < self.life.rows and 0 <= col < self.life.cols:
                        self.life.curr_generation[row][col] ^= 1

            if not self.paused and self.life.is_changing and not self.life.is_max_generations_exceeded:
                self.life.step()

            self.draw_grid()
            self.draw_lines()
            pygame.display.flip()
            clock.tick(self.speed)
        pygame.quit()


if __name__ == "__main__":
    gui = GUI(GameOfLife((30, 40), max_generations=200))
    gui.run()
