import pygame
from life import GameOfLife
from pygame.locals import (  # pylint: disable=no-name-in-module
    K_SPACE,
    KEYDOWN,
    MOUSEBUTTONDOWN,
    QUIT,
)
from ui import UI


class GUI(UI):
    def __init__(self, life: GameOfLife, cell_size: int = 10, speed: int = 10) -> None:
        super().__init__(life)
        # добавляю:
        self.cell_size = cell_size
        self.speed = speed
        # Размер окна в пикселях: число клеток, умноженное на размер одной клетки
        self.width = life.cols * cell_size
        self.height = life.rows * cell_size
        self.screen_size = self.width, self.height
        self.screen = pygame.display.set_mode(self.screen_size)

    def draw_lines(self) -> None:
        # Copy from previous assignment
        # Вертикальные линии через каждые cell_size пикселей слева направо
        for x in range(0, self.width, self.cell_size):
            pygame.draw.line(self.screen, pygame.Color("black"), (x, 0), (x, self.height))
        # Горизонтальные линии через каждые cell_size пикселей сверху вниз
        for y in range(0, self.height, self.cell_size):
            pygame.draw.line(self.screen, pygame.Color("black"), (0, y), (self.width, y))

    def draw_grid(self) -> None:
        # Copy from previous assignment
        for row in range(self.life.rows):
            for col in range(self.life.cols):
                # Живая клетка зелёная, мёртвая белая
                alive = self.life.curr_generation[row][col]
                color = pygame.Color("green") if alive else pygame.Color("white")
                # первым идёт x (тсолбец), вторым y (строка)
                rect = (col * self.cell_size, row * self.cell_size, self.cell_size, self.cell_size)
                pygame.draw.rect(self.screen, color, rect)

    def run(self) -> None:
        # Copy from previous assignment
        pygame.init()  # pylint: disable=no-member
        clock = pygame.time.Clock()
        pygame.display.set_caption("Game of Life")
        self.screen.fill(pygame.Color("white"))

        paused = False
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == QUIT:
                    running = False
                elif event.type == KEYDOWN and event.key == K_SPACE:
                    # Пробел переключает паузу
                    paused = not paused
                    pygame.display.set_caption("Game of Life (пауза)" if paused else "Game of Life")
                elif event.type == MOUSEBUTTONDOWN and event.button == 1 and paused:
                    # Левая кнопка мыши на паузе: переключаем клетку под курсором.
                    # event.pos это координаты в пикселях (x, y). Целочисленное деление
                    # на размер клетки переводит их в номер столбца и строки.
                    x, y = event.pos
                    row, col = y // self.cell_size, x // self.cell_size
                    # 1 - 0 = 1 и 1 - 1 = 0: так живая клетка становится мёртвой и наоборот
                    self.life.curr_generation[row][col] = 1 - self.life.curr_generation[row][col]

            # Сначала закрашиваем клетки, потом поверх рисуем линии сетки
            self.draw_grid()
            self.draw_lines()
            pygame.display.flip()

            if not paused:
                self.life.step()
                # Игра заканчивается, если поле застыло (или вымерло) либо достигнут лимит поколений
                if not self.life.is_changing or self.life.is_max_generations_exceeded:
                    running = False
            clock.tick(self.speed)
        pygame.quit()  # pylint: disable=no-member


if __name__ == "__main__":
    game = GUI(GameOfLife((24, 32)), cell_size=20)
    game.run()
