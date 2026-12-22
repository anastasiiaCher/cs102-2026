"""Графическая версия. Пробел — пауза, щелчок — изменение клетки."""

import pygame
from life import GameOfLife
from ui import UI


class GUI(UI):
    """Отображение поля в окне pygame."""

    def __init__(self, life: GameOfLife, cell_size: int = 10, speed: int = 10) -> None:
        super().__init__(life)
        self.cell_size = cell_size
        self.speed = speed
        self.width = life.cols * cell_size
        self.height = life.rows * cell_size
        self.screen = pygame.display.set_mode((self.width, self.height))
        self.paused = False

    def draw_lines(self) -> None:
        """Нарисовать сетку поверх клеток."""
        for x in range(0, self.width, self.cell_size):
            pygame.draw.line(self.screen, "black", (x, 0), (x, self.height))
        for y in range(0, self.height, self.cell_size):
            pygame.draw.line(self.screen, "black", (0, y), (self.width, y))

    def draw_grid(self) -> None:
        """Очистить фон и закрасить живые клетки."""
        self.screen.fill("white")
        size = self.cell_size
        for i, row in enumerate(self.life.curr_generation):
            for j, cell in enumerate(row):
                if cell == 1:
                    pygame.draw.rect(self.screen, "green", (j * size, i * size, size, size))

    def run(self) -> None:
        """Обработать события и обновить поле."""
        pygame.init()
        clock = pygame.time.Clock()
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
                    running = False
                elif event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                    self.paused = not self.paused
                elif self.paused and event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    x, y = event.pos
                    row, col = y // self.cell_size, x // self.cell_size
                    grid = self.life.curr_generation
                    grid[row][col] = 1 - grid[row][col]
                    # После редактирования заново проверяем устойчивость поля.
                    self.life.prev_generation = self.life.create_grid()

            self.draw_grid()
            self.draw_lines()
            stopped = self.life.is_max_generations_exceeded or not self.life.is_changing
            state = "Пауза" if self.paused else ("Завершено" if stopped else "Игра")
            pygame.display.set_caption(f"{state} | Поколение {self.life.generations} | Space / Esc")
            pygame.display.flip()
            clock.tick(self.speed)
            if running and not self.paused and not stopped:
                self.life.step()
        pygame.quit()


if __name__ == "__main__":
    GUI(GameOfLife((30, 40)), cell_size=20).run()
