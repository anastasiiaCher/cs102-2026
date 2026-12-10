import pygame
from pygame.locals import KEYDOWN, K_SPACE, MOUSEBUTTONDOWN, QUIT

from life import GameOfLife
from ui import UI


class GUI(UI):
    def __init__(self, life: GameOfLife, cell_size: int = 10, speed: int = 10) -> None:
        super().__init__(life)
        self.cell_size = cell_size
        self.speed = speed
        self.paused = False

        self.width = life.cols * cell_size
        self.height = life.rows * cell_size
        self.screen = pygame.display.set_mode((self.width, self.height))

    def draw_lines(self) -> None:
        """ Отрисовать сетку. """
        for x in range(0, self.width, self.cell_size):
            pygame.draw.line(self.screen, pygame.Color("black"), (x, 0), (x, self.height))
        for y in range(0, self.height, self.cell_size):
            pygame.draw.line(self.screen, pygame.Color("black"), (0, y), (self.width, y))

    def draw_grid(self) -> None:
        """ Отрисовать состояние клеток. """
        for row, line in enumerate(self.life.curr_generation):
            for col, cell in enumerate(line):
                color = pygame.Color("green") if cell else pygame.Color("white")
                rect = (col * self.cell_size, row * self.cell_size, self.cell_size, self.cell_size)
                pygame.draw.rect(self.screen, color, rect)

    def toggle_cell(self, pos) -> None:
        """ Изменить состояние клетки, по которой кликнули. """
        x, y = pos
        row, col = y // self.cell_size, x // self.cell_size
        if 0 <= row < self.life.rows and 0 <= col < self.life.cols:
            self.life.curr_generation[row][col] ^= 1
            # поле изменено вручную: прошлое поколение больше не актуально
            # иначе игра могла бы остаться завершённой
            self.life.prev_generation = []

    def handle_event(self, event) -> bool:
        """ Обработать событие. Вернуть False, если окно нужно закрыть. """
        if event.type == QUIT:
            return False
        if event.type == KEYDOWN and event.key == K_SPACE:
            self.paused = not self.paused
        elif event.type == MOUSEBUTTONDOWN and event.button == 1 and self.paused:
            self.toggle_cell(event.pos)
        return True

    def run(self) -> None:
        pygame.init()
        clock = pygame.time.Clock()
        running = True

        while running:
            for event in pygame.event.get():
                running = self.handle_event(event) and running

            finished = self.life.is_max_generations_exceeded or not self.life.is_changing
            if finished:
                status = "завершена"
            elif self.paused:
                status = "пауза"
            else:
                status = "идёт"
            pygame.display.set_caption(
                f"Game of Life: поколение {self.life.generations}, {status} (пробел - пауза)"
            )

            self.draw_grid()
            self.draw_lines()
            pygame.display.flip()

            if not self.paused and not finished:
                self.life.step()
            clock.tick(self.speed)

        pygame.quit()


if __name__ == "__main__":
    GUI(GameOfLife((48, 64)), cell_size=10, speed=10).run()
