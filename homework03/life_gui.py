"""
Игра в жизнь с графическим интерфейсом.
"""

import pygame
from pygame.locals import *

from life import GameOfLife
from ui import UI


class GUI(UI):
    def __init__(self, life: GameOfLife, cell_size: int = 10, speed: int = 10) -> None:
        super().__init__(life)

        self.cell_size = cell_size
        self.speed = speed
        self.width = cell_size * self.life.cols
        self.height = cell_size * self.life.rows
        self.screen_size = (self.width, self.height)
        self.screen = pygame.display.set_mode(self.screen_size)

    def draw_lines(self) -> None:
        """Отрисовать сетку"""
        for x in range(0, self.width, self.cell_size):
            pygame.draw.line(
                self.screen, pygame.Color("black"), (x, 0), (x, self.height)
            )
        for y in range(0, self.height, self.cell_size):
            pygame.draw.line(
                self.screen, pygame.Color("black"), (0, y), (self.width, y)
            )

    def draw_grid(self) -> None:
        """Отрисовка списка клеток с закрашиванием их в соответствующие цвета."""
        for row in range(self.life.rows):
            for col in range(self.life.cols):
                color = (
                    pygame.Color("green")
                    if self.life.curr_generation[row][col] == 1
                    else pygame.Color("white")
                )
                rect = (
                    col * self.cell_size,
                    row * self.cell_size,
                    self.cell_size,
                    self.cell_size,
                )
                pygame.draw.rect(self.screen, color, rect)

    def run(self) -> None:
        """Запустить игру"""
        pygame.init()
        clock = pygame.time.Clock()
        pygame.display.set_caption("Game of Life")
        self.screen.fill(pygame.Color("white"))

        running = True
        paused = False

        while running:
            # обработка событий: выход, пауза и добавление существ на лкм
            for event in pygame.event.get():
                if event.type == QUIT:
                    running = False
                #  Реализация паузы - нажатие на пробел останавливает игру до повторного нажатия
                elif event.type == KEYDOWN and event.key == K_SPACE:
                    paused = not paused
                elif event.type == MOUSEBUTTONDOWN and event.button == 1 and paused:
                    x, y = event.pos  # координаты нажатия
                    col = x // self.cell_size
                    row = y // self.cell_size
                    if (
                        0 <= row < self.life.rows and 0 <= col < self.life.cols
                    ):  # проверка, что нажатие внутри поля
                        self.life.curr_generation[row][col] ^= 1

            self.draw_grid()
            self.draw_lines()

            if not paused:
                if self.life.is_changing and not self.life.is_max_generations_exceeded:
                    self.life.step()
                else:
                    paused = True

            # рендер
            pygame.display.flip()
            # FPS
            clock.tick(self.speed)
        pygame.quit()


if __name__ == "__main__":
    life = GameOfLife((48, 64))
    gui = GUI(life, cell_size=10, speed=10)
    gui.run()
