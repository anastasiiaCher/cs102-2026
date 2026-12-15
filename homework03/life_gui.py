import pygame
from life import GameOfLife
from pygame.locals import K_SPACE, KEYDOWN, MOUSEBUTTONDOWN, QUIT
from ui import UI


class GUI(UI):
    def __init__(self, life: GameOfLife, cell_size: int = 10, speed: int = 10) -> None:
        super().__init__(life)
        self.cell_size = cell_size
        self.speed = speed
        self.width = self.life.cols * cell_size
        self.height = self.life.rows * cell_size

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
        """Отобразить состояние клеток"""
        colors = {1: "green", 0: "white"}
        for i, row in enumerate(self.life.curr_generation):
            for j, cell in enumerate(row):
                pygame.draw.rect(
                    self.screen,
                    pygame.Color(colors[cell]),
                    (
                        j * self.cell_size,
                        i * self.cell_size,
                        self.cell_size,
                        self.cell_size,
                    ),
                )

    def toggle_cell(self, pos: tuple) -> None:
        j = pos[0] // self.cell_size
        i = pos[1] // self.cell_size
        if 0 <= i < self.life.rows and 0 <= j < self.life.cols:
            self.life.curr_generation[i][j] ^= 1

    def run(self) -> None:
        """Запустить игру"""
        pygame.init()
        clock = pygame.time.Clock()
        pygame.display.set_caption("Game of Life")
        self.screen = pygame.display.set_mode((self.width, self.height))
        running = True
        paused = False
        while running:
            for event in pygame.event.get():
                if event.type == QUIT:
                    running = False
                elif event.type == KEYDOWN and event.key == K_SPACE:
                    paused = not paused
                elif event.type == MOUSEBUTTONDOWN and event.button == 1 and paused:
                    self.toggle_cell(event.pos)
            self.screen.fill(pygame.Color("white"))
            self.draw_grid()
            self.draw_lines()
            pygame.display.flip()
            if not paused:
                self.life.step()
                if self.life.is_max_generations_exceeded or not self.life.is_changing:
                    paused = True
            clock.tick(self.speed)
        pygame.quit()
