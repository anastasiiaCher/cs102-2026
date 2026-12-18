import pygame
from life import GameOfLife
from pygame.locals import *
from ui import UI


class GUI(UI):
    def __init__(self, life: GameOfLife, cell_size: int = 10, speed: int = 10) -> None:
        super().__init__(life)
        self.cell_size = cell_size
        self.speed = speed

        # Размер окна зависит от размера поля и размера клетки
        self.width = self.life.cols * self.cell_size
        self.height = self.life.rows * self.cell_size
        self.screen = pygame.display.set_mode((self.width, self.height))

    def draw_lines(self) -> None:
        """Отрисовать сетку"""
        for x in range(0, self.width, self.cell_size):
            pygame.draw.line(self.screen, pygame.Color("black"), (x, 0), (x, self.height))
        for y in range(0, self.height, self.cell_size):
            pygame.draw.line(self.screen, pygame.Color("black"), (0, y), (self.width, y))

    def draw_grid(self) -> None:
        """Отрисовка клеток: живые зелёные, мёртвые белые"""
        for row, values in enumerate(self.life.curr_generation):
            for col, value in enumerate(values):
                color = pygame.Color("green") if value else pygame.Color("white")
                rect = (col * self.cell_size, row * self.cell_size, self.cell_size, self.cell_size)
                pygame.draw.rect(self.screen, color, rect)

    def toggle_cell(self, pos: tuple[int, int]) -> None:
        """Поменять состояние клетки, на которую нажали мышкой"""
        x, y = pos
        row, col = y // self.cell_size, x // self.cell_size
        if 0 <= row < self.life.rows and 0 <= col < self.life.cols:
            self.life.curr_generation[row][col] = 1 - self.life.curr_generation[row][col]

    def run(self) -> None:
        """Запустить игру. Пробел — пауза, клик мышкой на паузе — поменять клетку"""
        pygame.init()
        clock = pygame.time.Clock()
        pygame.display.set_caption("Game of Life")
        self.screen.fill(pygame.Color("white"))

        running = True
        paused = False
        while running:
            for event in pygame.event.get():
                if event.type == QUIT:
                    running = False
                elif event.type == KEYDOWN and event.key == K_SPACE:
                    paused = not paused
                    pygame.display.set_caption("Game of Life (pause)" if paused else "Game of Life")
                elif event.type == MOUSEBUTTONDOWN and event.button == 1 and paused:
                    self.toggle_cell(event.pos)

            self.draw_grid()
            self.draw_lines()

            if not paused and self.life.is_changing and not self.life.is_max_generations_exceeded:
                self.life.step()

            pygame.display.flip()
            clock.tick(self.speed)
        pygame.quit()


if __name__ == "__main__":
    game = GameOfLife((30, 40), max_generations=500)
    gui = GUI(game, cell_size=20)
    gui.run()
