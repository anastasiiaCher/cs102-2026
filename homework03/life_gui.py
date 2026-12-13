import pygame
from life import GameOfLife
from pygame.locals import *
from ui import UI


class GUI(UI):
    def __init__(self, life: GameOfLife, cell_size: int = 10, speed: int = 10) -> None:
        super().__init__(life)
        self.cell_size = cell_size
        self.speed = speed
        # размер окна зависит от размера поля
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
                if self.life.curr_generation[row][col] == 1:
                    color = pygame.Color("green")
                else:
                    color = pygame.Color("white")
                x = col * self.cell_size
                y = row * self.cell_size
                pygame.draw.rect(self.screen, color, (x, y, self.cell_size, self.cell_size))

    def run(self) -> None:
        pygame.init()
        clock = pygame.time.Clock()
        pygame.display.set_caption("Game of Life")

        running = True
        paused = False
        while running:
            for event in pygame.event.get():
                if event.type == QUIT:
                    running = False
                # пробел ставит на паузу и снимает с паузы
                elif event.type == KEYDOWN and event.key == K_SPACE:
                    paused = not paused
                # на паузе мышкой можно оживить или убить клетку
                elif event.type == MOUSEBUTTONDOWN and paused:
                    x, y = event.pos
                    row = y // self.cell_size
                    col = x // self.cell_size
                    if self.life.curr_generation[row][col] == 1:
                        self.life.curr_generation[row][col] = 0
                    else:
                        self.life.curr_generation[row][col] = 1

            self.draw_grid()
            self.draw_lines()
            pygame.display.flip()

            if not paused and self.life.is_changing and not self.life.is_max_generations_exceeded:
                self.life.step()
            clock.tick(self.speed)
        pygame.quit()


if __name__ == "__main__":
    game = GameOfLife((24, 32))
    gui = GUI(game, cell_size=20)
    gui.run()
