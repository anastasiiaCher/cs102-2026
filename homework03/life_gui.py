import pygame
from life import GameOfLife
from pygame.locals import *
from ui import UI


class GUI(UI):
    def __init__(self, life: GameOfLife, cell_size: int = 10, speed: int = 10) -> None:
        super().__init__(life)

    def draw_lines(self) -> None:
        # Создание вертикальных линий игровой сетки
        for x in range(0, self.life.cols * 10 + 1, 10):
            pygame.draw.line(
                self.screen, pygame.Color("black"), (x, 0), (x, self.life.rows * 10)
            )

        # Создание горизонтальных линий игровой сетки
        for y in range(0, self.life.rows * 10 + 1, 10):
            pygame.draw.line(
                self.screen, pygame.Color("black"), (0, y), (self.life.cols * 10, y)
            )

    def draw_grid(self) -> None:
        # Перебор всех строк и столбцов игрового поля
        for row in range(self.life.rows):
            for col in range(self.life.cols):
                if (
                    self.life.curr_generation[row][col] == 1
                ):  # Определение цвета клетки по её состоянию
                    color = pygame.Color("green")
                else:
                    color = pygame.Color("white")

                pygame.draw.rect(self.screen, color, (col * 10, row * 10, 10, 10))

    def run(self) -> None:
        # Инициализация библиотеки pygame
        pygame.init()

        # Создание графического окна
        self.screen = pygame.display.set_mode(
            (self.life.cols * 10, self.life.rows * 10)
        )

        pygame.display.set_caption("Game of Life")

        clock = pygame.time.Clock()
        paused = False
        running = True

        while running:
            for event in pygame.event.get():
                if event.type == QUIT:  # Закрытие игрового окна
                    running = False

                elif event.type == KEYDOWN:
                    # Выход из игры по клавише Q
                    if event.key == K_q:
                        running = False

                    # Переключение состояния паузы по клавише Space
                    elif event.key == K_SPACE:
                        paused = not paused

                elif (
                    event.type
                    == MOUSEBUTTONDOWN  # Изменение состояния клетки мышью во время паузы
                    and event.button == 1
                    and paused
                ):
                    x, y = event.pos  # Координаты курсора

                    # Координаты клетки в таблице
                    col = x // 10
                    row = y // 10

                    # Проверка границ игрового поля
                    if 0 <= row < self.life.rows and 0 <= col < self.life.cols:
                        self.life.curr_generation[row][col] = (
                            1 - self.life.curr_generation[row][col]
                        )

            self.screen.fill(pygame.Color("white"))

            self.draw_grid()
            self.draw_lines()

            pygame.display.flip()

            if not paused:
                if self.life.is_max_generations_exceeded or not self.life.is_changing:
                    running = False
                else:
                    self.life.step()

            clock.tick(10)  # Частота обновления игрового цикла

        pygame.quit()


if __name__ == "__main__":
    life = GameOfLife((40, 60), max_generations=1000)
    gui = GUI(life)
    gui.run()
