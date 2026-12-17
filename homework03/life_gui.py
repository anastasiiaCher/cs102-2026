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
        self.screen = pygame.display.set_mode((self.width, self.height))

    def draw_lines(self) -> None:
        for x in range(0, self.width, self.cell_size):
            pygame.draw.line(self.screen, pygame.Color("black"), (x, 0), (x, self.height))
        for y in range(0, self.height, self.cell_size):
            pygame.draw.line(self.screen, pygame.Color("black"), (0, y), (self.width, y))

    def draw_grid(self) -> None:
        for row in range(self.life.rows):
            for col in range(self.life.cols):
                color = pygame.Color("green" if self.life.curr_generation[row][col] == 1 else "white")
                rect = (col * self.cell_size, row * self.cell_size, self.cell_size, self.cell_size)
                pygame.draw.rect(self.screen, color, rect)

    def toggle_cell(self, pos: tuple) -> None:
        x, y = pos
        col = x // self.cell_size
        row = y // self.cell_size
        self.life.curr_generation[row][col] = 1 - self.life.curr_generation[row][col]
        # после правки игра снова считается меняющейся
        self.life.prev_generation = self.life.create_grid()

    def run(self) -> None:
        pygame.init()
        clock = pygame.time.Clock()
        paused = False
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == QUIT:
                    running = False
                elif event.type == KEYDOWN and event.key == K_SPACE:
                    paused = not paused
                elif event.type == MOUSEBUTTONDOWN and event.button == 1 and paused:
                    self.toggle_cell(event.pos)

            pygame.display.set_caption("Game of Life (пауза)" if paused else "Game of Life")
            self.draw_grid()
            self.draw_lines()
            pygame.display.flip()

            if not paused and self.life.is_changing and not self.life.is_max_generations_exceeded:
                self.life.step()
            clock.tick(self.speed)
        pygame.quit()


if __name__ == "__main__":
    ui = GUI(GameOfLife((24, 32)), cell_size=20)
    ui.run()
