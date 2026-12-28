"""Графическая версия с паузой и редактированием поля."""

import pygame
from life import GameOfLife
from ui import UI


class GUI(UI):
    """Показать поле в Pygame и передавать действия пользователя модели."""

    def __init__(self, life: GameOfLife, cell_size: int = 10, speed: int = 10) -> None:
        super().__init__(life)
        if cell_size <= 0:
            raise ValueError("Размер клетки должен быть положительным")
        self.cell_size = cell_size
        self.speed = speed
        self.paused = False
        self.screen = pygame.display.set_mode((life.cols * cell_size, life.rows * cell_size))

    def draw_lines(self) -> None:
        """Нарисовать линии поверх клеток."""
        width, height = self.screen.get_size()
        for x in range(0, width, self.cell_size):
            pygame.draw.line(self.screen, "black", (x, 0), (x, height))
        for y in range(0, height, self.cell_size):
            pygame.draw.line(self.screen, "black", (0, y), (width, y))

    def draw_grid(self) -> None:
        """Очистить фон и закрасить живые клетки."""
        self.screen.fill("white")
        size = self.cell_size
        for row, cells in enumerate(self.life.curr_generation):
            for col, alive in enumerate(cells):
                if alive:
                    pygame.draw.rect(self.screen, "green", (col * size, row * size, size, size))

    def run(self) -> None:
        """Пробел переключает паузу, левый щелчок на паузе меняет клетку."""
        pygame.display.set_caption("Game of Life")
        clock = pygame.time.Clock()
        try:
            while True:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        return
                    if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                        self.paused = not self.paused
                    if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and self.paused:
                        x, y = event.pos
                        if self.screen.get_rect().collidepoint(x, y):
                            row = y // self.cell_size
                            col = x // self.cell_size
                            grid = self.life.curr_generation
                            grid[row][col] = 1 - grid[row][col]

                self.draw_grid()
                self.draw_lines()
                pygame.display.flip()
                clock.tick(self.speed)

                if not self.paused:
                    self.life.step()
                    if self.life.is_max_generations_exceeded or not self.life.is_changing:
                        self.paused = True
        finally:
            pygame.quit()


if __name__ == "__main__":
    GUI(GameOfLife((24, 36)), cell_size=22, speed=6).run()
