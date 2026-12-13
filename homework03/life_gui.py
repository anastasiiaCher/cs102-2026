"""
Графический интерфейс игры "Жизнь"
"""

import pygame

from life import GameOfLife
from ui import UI


class GUI(UI):
    """
    Класс для создания графического интерфейса
    """

    def __init__(self, life: GameOfLife, cell_size: int = 10, speed: int = 10) -> None:
        super().__init__(life)
        self.cell_size = cell_size
        self.width = self.life.cols * self.cell_size
        self.height = self.life.rows * self.cell_size
        self.screen_size = (self.width, self.height)
        self.screen = pygame.display.set_mode(self.screen_size)
        self.speed = speed

    def draw_lines(self) -> None:
        """Отрисовать сетку."""
        for x in range(0, self.width, self.cell_size):
            pygame.draw.line(self.screen, pygame.Color("black"), (x, 0), (x, self.height))
        for y in range(0, self.height, self.cell_size):
            pygame.draw.line(self.screen, pygame.Color("black"), (0, y), (self.width, y))

    def draw_grid(self) -> None:
        """Отрисовка списка клеток с закрашиванием их в соответствующие цвета."""
        for r in range(self.life.rows):
            for c in range(self.life.cols):
                color = pygame.Color("green") if self.life.curr_generation[r][c] == 1 else pygame.Color("white")
                rect = (
                    c * self.cell_size,
                    r * self.cell_size,
                    self.cell_size,
                    self.cell_size,
                )
                pygame.draw.rect(self.screen, color, rect)

    def run(self) -> None:
        """Запустить игру."""
        pygame.init()
        clock = pygame.time.Clock()
        pygame.display.set_caption("Game of Life")
        self.screen.fill(pygame.Color("white"))

        running = True
        paused = False
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif (
                    event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE
                ):  # Ставим игру на паузу клавишей пробела
                    paused = not paused
                    caption = "Game of Life (Pause)" if paused else "Game of Life"
                    pygame.display.set_caption(caption)
                # По нажатию левой кнопки мыши меняем состояние клетки
                elif event.type == pygame.MOUSEBUTTONDOWN and paused and event.button == 1:
                    mouse_x, mouse_y = event.pos
                    col = mouse_x // self.cell_size
                    row = mouse_y // self.cell_size
                    # определяем новое состояние клетки
                    if 0 <= row < self.life.rows and 0 <= col < self.life.cols:
                        self.life.curr_generation[row][col] = 1 - self.life.curr_generation[row][col]
                        # 1 -> 1-1=0, 0 -> 1-0=1

            # Отрисовка списка клеток и сетки
            self.draw_grid()
            self.draw_lines()

            # Шаг игры выполняется только когда нет паузы
            if not paused and self.life.is_changing and not self.life.is_max_generations_exceeded:
                self.life.step()

            pygame.display.flip()
            clock.tick(self.speed)
        pygame.quit()


if __name__ == "__main__":
    game = GameOfLife((30, 40), randomize=True)
    gui = GUI(game, cell_size=20, speed=10)
    gui.run()
