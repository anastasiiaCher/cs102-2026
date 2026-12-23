import pygame

from life import GameOfLife
from ui import UI


class GUI(UI):
    """Представлять игру в окне Pygame."""

    def __init__(
        self,
        life: GameOfLife,
        cell_size: int = 10,
        speed: int = 10,
    ) -> None:
        """Настроить размер окна, клетки и скорость игры."""
        super().__init__(life)
        self.cell_size = cell_size
        self.speed = speed
        self.width = life.cols * cell_size
        self.height = life.rows * cell_size
        self.screen = pygame.display.set_mode((self.width, self.height))

    def draw_lines(self) -> None:
        """Отрисовать линии сетки."""
        for x in range(0, self.width, self.cell_size):
            pygame.draw.line(self.screen, "black", (x, 0), (x, self.height))
        for y in range(0, self.height, self.cell_size):
            pygame.draw.line(self.screen, "black", (0, y), (self.width, y))

    def draw_grid(self) -> None:
        """Отобразить состояние клеток."""
        self.screen.fill("white")
        size = self.cell_size
        for row, cells in enumerate(self.life.curr_generation):
            for col, alive in enumerate(cells):
                if alive:
                    pygame.draw.rect(
                        self.screen,
                        "green",
                        (col * size, row * size, size, size),
                    )

    def run(self) -> None:
        """Запустить графический цикл игры."""
        pygame.init()
        pygame.display.set_caption(
            "Игра «Жизнь» — пробел: пауза, левая кнопка: изменить клетку"
        )
        clock = pygame.time.Clock()
        paused = False
        try:
            while True:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        return
                    if (
                        event.type == pygame.KEYDOWN
                        and event.key == pygame.K_SPACE
                    ):
                        paused = not paused
                    if (
                        paused
                        and event.type == pygame.MOUSEBUTTONDOWN
                        and event.button == 1
                    ):
                        x, y = event.pos
                        if 0 <= x < self.width and 0 <= y < self.height:
                            row, col = y // self.cell_size, x // self.cell_size
                            self.life.curr_generation[row][col] = (
                                1 - self.life.curr_generation[row][col]
                            )

                self.draw_grid()
                self.draw_lines()
                pygame.display.flip()
                clock.tick(self.speed)
                if not paused:
                    if (
                        self.life.is_max_generations_exceeded
                        or not self.life.is_changing
                    ):
                        return
                    self.life.step()
        finally:
            pygame.quit()


if __name__ == "__main__":
    GUI(GameOfLife((48, 64))).run()
