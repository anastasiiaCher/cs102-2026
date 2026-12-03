import pygame
from pygame.locals import K_SPACE, KEYDOWN, MOUSEBUTTONDOWN, QUIT

from life import GameOfLife
from ui import UI

# pylint: disable=no-member, no-name-in-module


class GUI(UI):
    def __init__(self, life: GameOfLife, cell_size: int = 10, speed: int = 10) -> None:
        super().__init__(life)
        self.cell_size = cell_size
        self.speed = speed

        # Размеры окна
        self.width = self.life.cols * self.cell_size
        self.height = self.life.rows * self.cell_size
        self.screen = pygame.display.set_mode((self.width, self.height))

        # ВОТ ЭТА СТРОКА НУЖНА:
        self.paused = False

    def draw_lines(self) -> None:
        # Copy from previous assignment
        for x in range(0, self.width, self.cell_size):
            pygame.draw.line(
                self.screen, pygame.Color("black"), (x, 0), (x, self.height)
            )
        for y in range(0, self.height, self.cell_size):
            pygame.draw.line(
                self.screen, pygame.Color("black"), (0, y), (self.width, y)
            )

    def draw_grid(self) -> None:
        # Copy from previous assignment
        for row in range(self.life.rows):
            for col in range(self.life.cols):
                color = (
                    pygame.Color("green")
                    if self.life.curr_generation[row][col] == 1
                    else pygame.Color("white")
                )
                pygame.draw.rect(
                    self.screen,
                    color,
                    (
                        col * self.cell_size,
                        row * self.cell_size,
                        self.cell_size,
                        self.cell_size,
                    ),
                )

    def run(self) -> None:
        # Copy from previous assignment
        pygame.init()
        clock = pygame.time.Clock()
        pygame.display.set_caption("Game of Life")

        running = True
        while running:
            for event in pygame.event.get():
                if event.type == QUIT:
                    running = False

                # Обработка нажатий клавиш
                elif event.type == KEYDOWN:
                    if event.key == K_SPACE:
                        # Переключаем паузу
                        self.paused = not self.paused
                        # Если снимаем с паузы, синхронизируем предыдущее поколение,
                        # чтобы игра не "дернулась" из-за изменений, сделанных мышкой
                        if not self.paused:
                            self.life.prev_generation = [
                                r[:] for r in self.life.curr_generation
                            ]

                # Обработка кликов мыши (только на паузе)
                elif event.type == MOUSEBUTTONDOWN:
                    if self.paused and event.button == 1:
                        x, y = event.pos
                        col = x // self.cell_size
                        row = y // self.cell_size
                        # Проверка, что кликнули внутри поля
                        if 0 <= row < self.life.rows and 0 <= col < self.life.cols:
                            # Инвертируем состояние: 0 -> 1, 1 -> 0
                            self.life.curr_generation[row][col] = (
                                1 - self.life.curr_generation[row][col]
                            )

            # Логика игры (только если не на паузе)
            if not self.paused:
                self.life.step()

            # Отрисовка
            self.screen.fill(pygame.Color("white"))  # Очищаем экран
            self.draw_grid()  # Рисуем клетки
            self.draw_lines()  # Рисуем сетку поверх

            # Меняем заголовок окна в зависимости от паузы
            if self.paused:
                pygame.display.set_caption("Game of Life [PAUSED]")
            else:
                pygame.display.set_caption("Game of Life")

            pygame.display.flip()  # Показываем нарисованное
            clock.tick(self.speed)  # Ограничиваем FPS

        pygame.quit()
