import random
import typing as tp

import pygame
from pygame.locals import *

Cell = tp.Tuple[int, int]
Cells = tp.List[int]
Grid = tp.List[Cells]


class GameOfLife:
    def __init__(
        self, width: int = 640, height: int = 480, cell_size: int = 10, speed: int = 10
    ) -> None:
        self.width = width
        self.height = height
        self.cell_size = cell_size

        self.screen_size = width, height
        self.screen = pygame.display.set_mode(self.screen_size)

        self.cell_width = self.width // self.cell_size
        self.cell_height = self.height // self.cell_size
        self.speed = speed

    def draw_lines(self) -> None:
        for x in range(0, self.width, self.cell_size):
            pygame.draw.line(
                self.screen, pygame.Color("black"), (x, 0), (x, self.height)
            )
        for y in range(0, self.height, self.cell_size):
            pygame.draw.line(
                self.screen, pygame.Color("black"), (0, y), (self.width, y)
            )

    def run(self) -> None:
        pygame.init()
        clock = pygame.time.Clock()
        pygame.display.set_caption("Game of Life")
        self.screen.fill(pygame.Color("white"))

        self.grid = self.create_grid(randomize=True)
        paused = False

        running = True
        while running:
            # Обработка событий
            for event in pygame.event.get():
                if event.type == QUIT:
                    running = False

                # Пауза
                if event.type == KEYDOWN:
                    if event.key == K_SPACE:
                        paused = not paused

                # Клик мыши (только на паузе)
                if event.type == MOUSEBUTTONDOWN and paused:
                    if event.button == 1:
                        mouse_x, mouse_y = event.pos
                        col = mouse_x // self.cell_size
                        row = mouse_y // self.cell_size

                        # Проверяем, что не вышли за пределы поля
                        if 0 <= row < self.cell_height:
                            if 0 <= col < self.cell_width:
                                # Инвертируем значение (0 -> 1, 1 -> 0)
                                if self.grid[row][col] == 1:
                                    self.grid[row][col] = 0
                                else:
                                    self.grid[row][col] = 1

            # Отрисовка
            self.screen.fill(pygame.Color("white"))
            self.draw_lines()
            self.draw_grid()

            # Обновление поколения (если не пауза)
            if not paused:
                self.grid = self.get_next_generation()

            pygame.display.flip()
            clock.tick(self.speed)

        pygame.quit()

    def create_grid(self, randomize: bool = False) -> Grid:
        grid = []
        for _ in range(self.cell_height):
            row = []
            for _ in range(self.cell_width):
                if randomize:
                    row.append(random.randint(0, 1))
                else:
                    row.append(0)
            grid.append(row)
        return grid

    def draw_grid(self) -> None:
        for r in range(self.cell_height):
            for c in range(self.cell_width):
                if self.grid[r][c] == 1:
                    color = pygame.Color("green")
                else:
                    color = pygame.Color("white")
                x = c * self.cell_size
                y = r * self.cell_size
                pygame.draw.rect(
                    self.screen, color, (x, y, self.cell_size, self.cell_size)
                )

    def get_neighbours(self, cell: Cell) -> Cells:
        r, c = cell
        neighbours = []
        for dr in [-1, 0, 1]:
            for dc in [-1, 0, 1]:
                if dr == 0 and dc == 0:
                    continue
                nr = (r + dr) % self.cell_height
                nc = (c + dc) % self.cell_width
                neighbours.append(self.grid[nr][nc])
        return neighbours

    def get_next_generation(self) -> Grid:
        new_grid = []
        for r in range(self.cell_height):
            new_row = []
            for c in range(self.cell_width):
                alive_neighbours = sum(self.get_neighbours((r, c)))
                if self.grid[r][c] == 1:
                    if alive_neighbours in (2, 3):
                        new_row.append(1)
                    else:
                        new_row.append(0)
                else:
                    if alive_neighbours == 3:
                        new_row.append(1)
                    else:
                        new_row.append(0)
            new_grid.append(new_row)
        return new_grid


if __name__ == "__main__":
    game = GameOfLife(640, 480, 20)
    game.run()
