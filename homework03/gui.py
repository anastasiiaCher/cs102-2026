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
                alive = self.life.curr_generation[row][col] == 1
                color = pygame.Color("green" if alive else "white")
                rect = (col * self.cell_size, row * self.cell_size, self.cell_size, self.cell_size)
                pygame.draw.rect(self.screen, color, rect)

    def toggle_cell(self, pos) -> None:
        x, y = pos
        col = x // self.cell_size
        row = y // self.cell_size
        self.life.curr_generation[row][col] = 1 - self.life.curr_generation[row][col]
        # чтобы после правки игра снова считалась меняющейся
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
    life = GameOfLife((24, 32))
    ui = GUI(life, cell_size=20)
    ui.run()
