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
        self.paused = False

    def draw_lines(self) -> None:
        """Отрисовать сетку"""
        for x in range(0, self.width, self.cell_size):
            pygame.draw.line(self.screen, pygame.Color("black"), (x, 0), (x, self.height))
        for y in range(0, self.height, self.cell_size):
            pygame.draw.line(self.screen, pygame.Color("black"), (0, y), (self.width, y))

    def draw_grid(self) -> None:
        """Отрисовать клетки"""
        for row in range(self.life.rows):
            for col in range(self.life.cols):
                color = pygame.Color("green") if self.life.curr_generation[row][col] else pygame.Color("white")
                rect = (col * self.cell_size, row * self.cell_size, self.cell_size, self.cell_size)
                pygame.draw.rect(self.screen, color, rect)

    def toggle_cell(self, position: tuple) -> None:
        """Изменить состояние клетки, по которой щёлкнули мышью"""
        x, y = position
        row, col = y // self.cell_size, x // self.cell_size
        self.life.curr_generation[row][col] = 1 - self.life.curr_generation[row][col]

    def run(self) -> None:
        """Запустить игру: пробел ставит на паузу, щелчок на паузе меняет клетку"""
        pygame.init()
        clock = pygame.time.Clock()
        pygame.display.set_caption("Game of Life")

        running = True
        while running:
            for event in pygame.event.get():
                if event.type == QUIT:
                    running = False
                elif event.type == KEYDOWN and event.key == K_SPACE:
                    self.paused = not self.paused
                elif event.type == MOUSEBUTTONDOWN and event.button == 1 and self.paused:
                    self.toggle_cell(event.pos)

            self.draw_grid()
            self.draw_lines()
            pygame.display.flip()

            if not self.paused and not self.life.is_max_generations_exceeded:
                self.life.step()
            clock.tick(self.speed)
        pygame.quit()


if __name__ == "__main__":
    game = GameOfLife((48, 64))
    ui = GUI(game, cell_size=10, speed=10)
    ui.run()
