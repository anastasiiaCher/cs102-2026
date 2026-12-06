import pygame
from pygame.locals import *
from life import GameOfLife
from ui import UI

class GUI(UI):

    def __init__(self, life: GameOfLife, cell_size: int = 10, speed: int = 10) -> None:
        super().__init__(life)
        self.cell_size = cell_size
        self.speed = speed
        
        # Вычисляем размеры окна на основе размеров сетки и размера клеток
        self.width = self.life.cols * self.cell_size
        self.height = self.life.rows * self.cell_size
        self.screen_size = self.width, self.height
        
        self.screen = pygame.display.set_mode(self.screen_size)

    def draw_lines(self) -> None:
        """ Рисуем сетку на поле """
        for x in range(0, self.width, self.cell_size):
            pygame.draw.line(self.screen, pygame.Color('black'), (x, 0), (x, self.height))
        for y in range(0, self.height, self.cell_size):
            pygame.draw.line(self.screen, pygame.Color('black'), (0, y), (self.width, y))

    def draw_grid(self) -> None:
        """ Отрисовка живых и мертвых клеток """
        for row in range(self.life.rows):
            for col in range(self.life.cols):
                color = pygame.Color('green') if self.life.curr_generation[row][col] == 1 else pygame.Color('white')
                pygame.draw.rect(
                    self.screen,
                    color,
                    (col * self.cell_size, row * self.cell_size, self.cell_size, self.cell_size)
                )

    def run(self) -> None:
        pygame.init()
        clock = pygame.time.Clock()
        pygame.display.set_caption('Game of Life')
        self.screen.fill(pygame.Color('white'))
        
        paused = False
        running = True
        
        while running:
            for event in pygame.event.get():
                if event.type == QUIT:
                    running = False
                elif event.type == KEYDOWN:
                    # Нажатие Пробела ставит игру на паузу и снимает с нее
                    if event.key == K_SPACE:
                        paused = not paused
                elif event.type == MOUSEBUTTONDOWN and paused:
                    # Клик мыши по клетке во время паузы меняет ее состояние (живая/мертвая)
                    x, y = event.pos
                    row = y // self.cell_size
                    col = x // self.cell_size
                    if 0 <= row < self.life.rows and 0 <= col < self.life.cols:
                        self.life.curr_generation[row][col] = 1 if self.life.curr_generation[row][col] == 0 else 0

            self.screen.fill(pygame.Color('white'))
            self.draw_grid()
            self.draw_lines()
            
            # Если игра не на паузе, делаем шаг вперед по правилам
            if not paused:
                if self.life.is_changing and not self.life.is_max_generations_exceeded:
                    self.life.step()

            pygame.display.flip()
            clock.tick(self.speed)
            
        pygame.quit()