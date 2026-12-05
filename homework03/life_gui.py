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
        self.screen = pygame.display.set_mode((self.width, self.height))   

    def draw_lines(self) -> None:
        # Copy from previous assignment
        for x in range(0, self.width, self.cell_size):
            pygame.draw.line(self.screen, pygame.Color("black"), (x, 0), (x, self.height))
        for y in range(0, self.height, self.cell_size):
            pygame.draw.line(self.screen, pygame.Color("black"), (0, y), (self.width, y))

    def draw_grid(self) -> None:
        # Copy from previous assignment
        for i in range(self.life.rows):
            for j in range(self.life.cols):
                if self.life.curr_generation[i][j] == 1:
                    color = pygame.Color("green")
                else:
                    color = pygame.Color("white")
                x = j * self.cell_size
                y = i * self.cell_size
                pygame.draw.rect(self.screen, color, (x + 1, y + 1, self.cell_size - 1, self.cell_size - 1))

    def run(self) -> None:
        # Copy from previous assignment
        pygame.init()
        clock = pygame.time.Clock()
        pygame.display.set_caption("Game of Life")
        self.screen.fill(pygame.Color("white"))

        paused = False  # пауза 
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == QUIT:
                    running = False
                # пауза по пробелу
                if event.type == KEYDOWN and event.key == K_SPACE:
                    paused = not paused
                # помечать клетки мышкой на паузе
                if event.type == MOUSEBUTTONDOWN and paused:
                    x, y = event.pos
                    i = y // self.cell_size
                    j = x // self.cell_size
                    if self.life.curr_generation[i][j] == 1:
                        self.life.curr_generation[i][j] = 0
                    else:
                        self.life.curr_generation[i][j] = 1
            self.draw_lines()

            # Отрисовка списка клеток
            # Выполнение одного шага игры (обновление состояния ячеек)
            self.draw_grid()
            if not paused:
                self.life.step()

            pygame.display.flip()
            clock.tick(self.speed)
        pygame.quit()


if __name__ == "__main__":
    life = GameOfLife((24, 32))
    gui = GUI(life, cell_size=20, speed=10)
    gui.run()