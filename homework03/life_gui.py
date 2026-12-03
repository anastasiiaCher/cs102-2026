import pygame
from life import GameOfLife

# pylint: disable-next=no-name-in-module
from pygame.locals import K_SPACE, KEYDOWN, MOUSEBUTTONDOWN, QUIT
from ui import UI


class GUI(UI):
    def __init__(self, life: GameOfLife, cell_size: int = 10, speed: int = 10) -> None:
        super().__init__(life)
        self.cell_size = cell_size
        self.speed = speed

        self.width = self.life.cols * self.cell_size
        self.height = self.life.rows * self.cell_size

        self.screen_size = (self.width, self.height)
        self.screen = pygame.display.set_mode(self.screen_size)

    def draw_lines(self) -> None:
        for x in range(0, self.width, self.cell_size):
            pygame.draw.line(self.screen, pygame.Color("black"), (x, 0), (x, self.height))
        for y in range(0, self.height, self.cell_size):
            pygame.draw.line(self.screen, pygame.Color("black"), (0, y), (self.width, y))

    def draw_grid(self) -> None:
        for i in range(self.life.rows):
            for j in range(self.life.cols):
                if self.life.curr_generation[i][j] == 1:
                    color = pygame.Color("green")
                else:
                    color = pygame.Color("white")

                x = j * self.cell_size
                y = i * self.cell_size

                pygame.draw.rect(
                    self.screen,
                    color,
                    (x, y, self.cell_size, self.cell_size),
                )

    def run(self) -> None:
        # pylint: disable-next=no-member
        pygame.init()
        clock = pygame.time.Clock()

        running = True
        paused = False

        while running:
            for event in pygame.event.get():
                if event.type == QUIT:
                    running = False

                if event.type == KEYDOWN:
                    if event.key == K_SPACE:
                        paused = not paused

                if event.type == MOUSEBUTTONDOWN and paused:
                    if event.button == 1:
                        x, y = event.pos
                        i = y // self.cell_size
                        j = x // self.cell_size

                        if 0 <= i < self.life.rows and 0 <= j < self.life.cols:
                            cell = self.life.curr_generation[i][j]
                            self.life.curr_generation[i][j] = 1 - cell

            if not running:
                break

            if self.life.is_max_generations_exceeded:
                paused = True

            if paused:
                pygame.display.set_caption("Game of Life - Paused")
            else:
                pygame.display.set_caption("Game of Life")

            self.draw_grid()
            self.draw_lines()
            pygame.display.flip()

            if not paused:
                self.life.step()

                if not self.life.is_changing:
                    paused = True

            clock.tick(self.speed)
        # pylint: disable-next=no-member
        pygame.quit()
