import pygame
from life import GameOfLife
from pygame.locals import *
from ui import UI


class GUI(UI):
    def __init__(self, life: GameOfLife, cell_size: int = 10, speed: int = 10) -> None:
        super().__init__(life)
        self.cell_size = cell_size
        self.speed = speed
        self.screen_size = life.cols * cell_size, life.rows * cell_size
        self.screen = pygame.display.set_mode(self.screen_size)

    def draw_lines(self) -> None:
        for x in range(0, self.screen_size[0], self.cell_size):
            pygame.draw.line(
                self.screen, pygame.Color("black"), (x, 0), (x, self.screen_size[1])
            )
        for y in range(0, self.screen_size[1], self.cell_size):
            pygame.draw.line(
                self.screen, pygame.Color("black"), (0, y), (self.screen_size[0], y)
            )

    def draw_grid(self) -> None:
        for i in range(self.life.rows):
            for j in range(self.life.cols):
                color = (
                    pygame.Color("green")
                    if self.life.curr_generation[i][j] == 1
                    else pygame.Color("white")
                )
                pygame.draw.rect(
                    self.screen,
                    color,
                    (
                        j * self.cell_size,
                        i * self.cell_size,
                        self.cell_size,
                        self.cell_size,
                    ),
                )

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
                elif event.type == KEYDOWN:
                    if event.key == K_SPACE:
                        paused = not paused
                elif event.type == MOUSEBUTTONDOWN and paused:
                    # Клик мышкой для изменения клетки (только на паузе)
                    x, y = event.pos
                    col = x // self.cell_size
                    row = y // self.cell_size
                    if 0 <= row < self.life.rows and 0 <= col < self.life.cols:
                        self.life.curr_generation[row][col] = (
                            1 - self.life.curr_generation[row][col]
                        )

            self.screen.fill(pygame.Color("white"))
            self.draw_lines()
            self.draw_grid()

            if not paused:
                self.life.step()
                # Если игра перестала меняться или достигла лимита поколений — ставим на паузу
                if not self.life.is_changing or self.life.is_max_generations_exceeded:
                    paused = True

            pygame.display.flip()
            clock.tick(self.speed)

        pygame.quit()


if __name__ == "__main__":
    # Создаем игру 30x40 клеток, с максимальным числом поколений 500
    life = GameOfLife((30, 40), max_generations=500)
    gui = GUI(life, cell_size=20, speed=10)
    gui.run()
