import argparse

import pygame
from life import GameOfLife
from ui import UI


class GUI(UI):
    def __init__(self, life: GameOfLife, cell_size: int = 10, speed: int = 10) -> None:
        super().__init__(life)
        self.cell_size = cell_size
        self.speed = speed
        self.width = life.cols * cell_size
        self.height = life.rows * cell_size
        self.paused = False
        self.screen: pygame.Surface

    def draw_lines(self) -> None:
        for x in range(0, self.width, self.cell_size):
            pygame.draw.line(self.screen, pygame.Color("black"), (x, 0), (x, self.height))
        for y in range(0, self.height, self.cell_size):
            pygame.draw.line(self.screen, pygame.Color("black"), (0, y), (self.width, y))

    def draw_grid(self) -> None:
        for row in range(self.life.rows):
            for col in range(self.life.cols):
                color = "green" if self.life.curr_generation[row][col] else "white"
                pygame.draw.rect(
                    self.screen,
                    pygame.Color(color),
                    (col * self.cell_size, row * self.cell_size, self.cell_size, self.cell_size),
                )

    def run(self) -> None:
        pygame.init()
        self.screen = pygame.display.set_mode((self.width, self.height))
        clock = pygame.time.Clock()
        running = True
        try:
            while running:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        running = False
                    elif event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_ESCAPE:
                            running = False
                        elif event.key == pygame.K_SPACE:
                            self.paused = not self.paused
                    elif event.type == pygame.MOUSEBUTTONDOWN and self.paused:
                        if event.button == 1:
                            x, y = event.pos
                            row, col = y // self.cell_size, x // self.cell_size
                            if 0 <= row < self.life.rows and 0 <= col < self.life.cols:
                                self.life.curr_generation[row][col] ^= 1
                if not running:
                    break
                if self.life.is_max_generations_exceeded:
                    self.paused = True
                status = "Paused" if self.paused else "Running"
                pygame.display.set_caption(
                    f"Game of Life | {status} | Generation {self.life.generations} | Space: pause"
                )
                self.draw_grid()
                self.draw_lines()
                pygame.display.flip()
                if not self.paused:
                    self.life.step()
                    if not self.life.is_changing or self.life.is_max_generations_exceeded:
                        self.paused = True
                clock.tick(self.speed)
        finally:
            pygame.quit()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("file", nargs="?", help="Initial grid file")
    parser.add_argument("--max-generations", type=int, default=None)
    args = parser.parse_args()
    life = GameOfLife.from_file(args.file) if args.file else GameOfLife((24, 32))
    life.max_generations = args.max_generations
    GUI(life, cell_size=20 if not args.file else 50, speed=5).run()
