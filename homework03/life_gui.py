import pygame

from life import GameOfLife
from ui import UI


class GUI(UI):
    def __init__(self, life: GameOfLife, cell_size: int = 10, speed: int = 10) -> None:
        super().__init__(life)
        self.cell_size = cell_size
        self.speed = speed
        self.width = self.life.cols * self.cell_size
        self.height = self.life.rows * self.cell_size

    def draw_lines(self) -> None:
        # Copy from previous assignment
        for x in range(0, self.width, self.cell_size):
            pygame.draw.line(
                self.screen, pygame.Color("white"), (x, 0), (x, self.height)
            )
        for y in range(0, self.height, self.cell_size):
            pygame.draw.line(
                self.screen, pygame.Color("white"), (0, y), (self.width, y)
            )

    def draw_grid(self) -> None:
        # Copy from previous assignment
        for row in range(self.life.rows):
            for col in range(self.life.cols):
                x = col * self.cell_size
                y = row * self.cell_size
                if self.life.curr_generation[row][col] == 1:
                    pygame.draw.rect(
                        self.screen,
                        pygame.Color("yellow"),
                        (x, y, self.cell_size, self.cell_size),
                    )
                else:
                    pygame.draw.rect(
                        self.screen,
                        pygame.Color("black"),
                        (x, y, self.cell_size, self.cell_size),
                    )

    def run(self) -> None:
        # Copy from previous assignment
        pygame.init()
        self.screen = pygame.display.set_mode((self.width, self.height))
        clock = pygame.time.Clock()
        pygame.display.set_caption("Game of Life")
        self.screen.fill(pygame.Color("black"))
        running = True
        paused = False
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                    paused = not paused
                    if paused:
                        pygame.display.set_caption("Игра «Жизнь» — пауза")
                    else:
                        pygame.display.set_caption("Игра «Жизнь»")
                if (
                    paused
                    and event.type == pygame.MOUSEBUTTONDOWN
                    and event.button == 1
                ):
                    x, y = event.pos

                    if 0 <= x < self.width and 0 <= y < self.height:
                        row = y // self.cell_size
                        col = x // self.cell_size

                        grid = self.life.curr_generation
                        grid[row][col] = 1 - grid[row][col]
            self.draw_grid()
            self.draw_lines()

            # Отрисовка списка клеток
            # Выполнение одного шага игры (обновление состояния ячеек)
            # PUT YOUR CODE HERE

            pygame.display.flip()
            if (
                not paused
                and self.life.is_changing
                and not self.life.is_max_generations_exceeded
            ):
                self.life.step()
            clock.tick(self.speed)
        pygame.quit()
