"""Графический интерфейс игры "Жизнь"."""

import pygame

from life import GameOfLife
from ui import UI


class GUI(UI):
    """Графическая реализация интерфейса игры "Жизнь"."""

    def __init__(self, life: GameOfLife, cell_size: int = 10, speed: int = 10) -> None:
        super().__init__(life)
        # сохраняем размер клетки и скорость игры
        self.cell_size = cell_size
        self.speed = speed
        # сохраняем ширину и высоту окна
        self.width = self.life.cols * self.cell_size
        self.height = self.life.rows * self.cell_size
        # инициализируем pygame
        pygame.init()
        # создаем графичское окно
        self.screen = pygame.display.set_mode((self.width, self.height))
        # в самом начале игра не стоит на паузе
        self.paused = False

    def draw_lines(self) -> None:
        """Отрисовать горизонтальные и вертикальные линии сетки."""
        # сначала рисуем вертикальные линии
        for x in range(0, self.width, self.cell_size):
            pygame.draw.line(self.screen, pygame.Color("black"), (x, 0), (x, self.height))
        # первые координаты начальные значения, вторые конечные
        # рисуем горизонтальные линии
        for y in range(0, self.height, self.cell_size):
            pygame.draw.line(self.screen, pygame.Color("black"), (0, y), (self.width, y))

    def draw_grid(self) -> None:
        """Отрисовать клетки текущего поколения."""
        # перебираем клетки матрицы
        for row in range(self.life.rows):
            for col in range(self.life.cols):
                # если клетка "живая" красим в зеленый, наоборот в белый
                if self.life.curr_generation[row][col]:
                    color = pygame.Color("green")
                else:
                    color = pygame.Color("white")
                # рисуем прямоугольник
                pygame.draw.rect(
                    self.screen, color, (col * self.cell_size, row * self.cell_size, self.cell_size, self.cell_size)
                )

    def run(self) -> None:
        """Запустить основной цикл графической версии игры."""
        # создаем переменные для контроля скорости игры,
        # игрового цикла и для запоминания изменений клеток в ручную
        clock = pygame.time.Clock()
        running = True
        edited = False
        # пока игровой цикл запущен
        while running:
            # получаем список событий, произошедших в графическом окне.
            for event in pygame.event.get():
                # если закрыли окно, заканчиваем цикл
                if event.type == pygame.QUIT:
                    running = False
                # или если мы нажали на пробел, то останавливаем игру
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE:
                        self.paused = not self.paused
                # если нажали мышкой, на левую
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    if self.paused and event.button == 1:
                        # получаем координаты
                        x, y = event.pos
                        # находим клетку, на которую нажали
                        row = y // self.cell_size
                        col = x // self.cell_size
                        # проверяем границы
                        if 0 <= row < self.life.rows and 0 <= col < self.life.cols:
                            # меняем состояние клетки
                            self.life.curr_generation[row][col] = 1 - self.life.curr_generation[row][col]
                            # запоминаем, что редактировали
                            edited = True
            # если цикл не запущен, завершаем
            if not running:
                break
            # рисуем игровое поле
            self.draw_grid()
            self.draw_lines()
            pygame.display.flip()
            # вычисляем следующее поколение
            if not self.paused:
                if not self.life.is_max_generations_exceeded and (self.life.is_changing or edited):
                    self.life.step()
                    edited = False
                else:
                    self.paused = True
            # скорость игры
            clock.tick(self.speed)

        pygame.quit()
