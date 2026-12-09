import pygame
from life import GameOfLife as Life
from life import Grid
from life_gui import GUI


# Прототип наследует правила игры из life.py и использует графическое окно для отрисовки.
class GameOfLife(Life):
    def __init__(self, width: int = 640, height: int = 480, cell_size: int = 10, speed: int = 10) -> None:
        # Делим размеры окна на размер клетки, чтобы узнать, сколько столбцов и строк поместится.
        self.cell_width = width // cell_size
        self.cell_height = height // cell_size
        super().__init__((self.cell_height, self.cell_width))
        self.width, self.height = self.screen_size = (width, height)
        self.speed = speed
        self.cell_size = cell_size
        self.ui = GUI(self, cell_size, speed)
        if self.screen_size != (self.ui.width, self.ui.height):
            self.ui.width, self.ui.height = self.screen_size
            self.ui.screen = pygame.display.set_mode(self.screen_size)
        self.screen = self.ui.screen

    @property
    def grid(self) -> Grid:
        # При чтении game.grid получаем текущее поле.
        return self.curr_generation

    @grid.setter
    def grid(self, value: Grid) -> None:
        # При присваивании game.grid заменяем текущее поле, например для проверки заданной расстановки.
        self.curr_generation = value

    def draw_lines(self) -> None:
        # Поручаем графическому интерфейсу нарисовать линии сетки.
        self.ui.draw_lines()

    def draw_grid(self) -> None:
        # Поручаем тому же интерфейсу закрасить клетки по их текущему состоянию.
        self.ui.draw_grid()

    def run(self) -> None:
        # Цикл показывает поле и вычисляет следующий шаг. Часы ограничивают скорость смены кадров.
        clock = pygame.time.Clock()
        pygame.display.set_caption("Жизнь")
        try:
            while True:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        return
                self.draw_grid()
                self.draw_lines()
                pygame.display.flip()
                clock.tick(self.speed)
                self.step()
        finally:
            pygame.quit()


if __name__ == "__main__":
    GameOfLife().run()
