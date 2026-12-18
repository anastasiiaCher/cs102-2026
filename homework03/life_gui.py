import pygame
from life import GameOfLife
from pygame.locals import *
from ui import UI


class GUI(UI):
    def __init__(self, life: GameOfLife, cell_size: int = 10, speed: int = 10) -> None:
        super().__init__(life)
        self.cell_size = cell_size
        self.speed = speed

        # Размер окна в пикселях считаем из размера поля в клетках
        self.width = self.life.cols * self.cell_size
        self.height = self.life.rows * self.cell_size
        self.screen = pygame.display.set_mode((self.width, self.height))

    def draw_lines(self) -> None:
        """ Отрисовать сетку """
        for x in range(0, self.width, self.cell_size):
            pygame.draw.line(self.screen, pygame.Color("black"), (x, 0), (x, self.height))
        for y in range(0, self.height, self.cell_size):
            pygame.draw.line(self.screen, pygame.Color("black"), (0, y), (self.width, y))

    def draw_grid(self) -> None:
        """ Отрисовка клеток: живые зелёным, мёртвые белым """
        for row in range(self.life.rows):
            for col in range(self.life.cols):
                if self.life.curr_generation[row][col] == 1:
                    colour = pygame.Color("green")
                else:
                    colour = pygame.Color("white")
                x = col * self.cell_size
                y = row * self.cell_size
                pygame.draw.rect(self.screen, colour, [x, y, self.cell_size, self.cell_size])

    def run(self) -> None:
        """ Запустить игру """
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
                # Пробел ставит игру на паузу и снимает с паузы
                elif event.type == KEYDOWN and event.key == K_SPACE:
                    paused = not paused
                # Клик мышью во время паузы меняет состояние клетки
                elif event.type == MOUSEBUTTONDOWN and paused:
                    x, y = event.pos
                    col = x // self.cell_size
                    row = y // self.cell_size
                    if 0 <= row < self.life.rows and 0 <= col < self.life.cols:
                        self.life.curr_generation[row][col] = 1 - self.life.curr_generation[row][col]

            self.draw_grid()
            self.draw_lines()

            # Шаг игры делаем, только если не пауза и игра ещё не закончилась
            game_over = not self.life.is_changing or self.life.is_max_generations_exceeded
            if not paused and not game_over:
                self.life.step()

            pygame.display.flip()
            clock.tick(self.speed)
        pygame.quit()


if __name__ == "__main__":
    life = GameOfLife((48, 64))
    gui = GUI(life, cell_size=10, speed=10)
    gui.run()
