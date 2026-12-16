import pygame
from life import GameOfLife
from pygame.locals import *
from ui import UI


class GUI(UI):
    def __init__(self, life: GameOfLife, cell_size: int = 10, speed: int = 10) -> None:
        super().__init__(life)

        self.cell_size = cell_size

        self.speed = speed

        # Вычисляем ширину окна
        self.width = self.life.cols * self.cell_size

        # Вычисляем высоту окна
        self.height = self.life.rows * self.cell_size

        # Сохраняем размеры окна
        self.screen_size = (self.width, self.height)

        # Создаём окно
        self.screen = pygame.display.set_mode(self.screen_size)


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
                pygame.draw.rect(self.screen, color, (x, y, self.cell_size, self.cell_size))


    def run(self) -> None:
        # Copy from previous assignment
        pygame.init()
        clock = pygame.time.Clock()
        pygame.display.set_caption("Game of Life")
        self.screen.fill(pygame.Color("white"))

        running = True
        paused = False

        while running:
            for event in pygame.event.get():
                if event.type == QUIT:
                    running = False

                elif event.type == KEYDOWN and event.key == K_SPACE:
                    paused = not paused

                elif event.type == MOUSEBUTTONDOWN and paused and event.button == 1:

                    x, y = event.pos

                    i = y // self.cell_size
                    j = x // self.cell_size

                    self.life.curr_generation[i][j] = 1 - self.life.curr_generation[i][j]

            self.draw_grid()
            self.draw_lines()

            pygame.display.flip()

            # Проверяем условия смены поколений
            if not paused and self.life.is_changing and not self.life.is_max_generations_exceeded:
                self.life.step()

            # Ограничиваем частоту кадров
            clock.tick(self.speed)

        pygame.quit()


if __name__ == "__main__":
    game = GameOfLife((24, 32))
    gui = GUI(game, cell_size=20, speed=5)
    gui.run()