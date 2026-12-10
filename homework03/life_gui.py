import pygame
from life import GameOfLife
from pygame.locals import *
from ui import UI


class GUI(UI):
    def __init__(self, life: GameOfLife, cell_size: int = 10, speed: int = 10) -> None: # cell_size — размер одной клетки в пикселях (по умолчанию 10), speed — скорость обновления игры (по умолчанию 10)
        super().__init__(life)
        self.cell_size = cell_size # сохраняем размер клетки и скорость в самом объекте
        self.speed = speed

        width = self.life.cols * self.cell_size
        height = self.life.rows * self.cell_size

        self.screen = pygame.display.set_mode((width, height)) # создаёт графическое окно
        self.clock = pygame.time.Clock() # создаёт объект часов. он нужен, чтобы контролировать скорость обновления игры (арг speed)

    def draw_lines(self) -> None:
        # Copy from previous assignment
        for row in range(self.life.rows + 1): # ставим +1 потому что мы и сначала поля ставим перед полем, и в конце: 0, 1, ..
            pygame.draw.line( # горизонтальные линии
                self.screen, # где рисуем
                (255, 255, 255), # цвет
                (0, row * self.cell_size), # начальная точка
                (self.life.cols * self.cell_size, row * self.cell_size) # конечная точка
            )

        for col in range(self.life.cols + 1): # вертикальные линии
            pygame.draw.line(
                self.screen,
                (255, 255, 255),
                (col * self.cell_size, 0),
                (col * self.cell_size, self.life.rows * self.cell_size)
            )
            

    def draw_grid(self) -> None:
        # Copy from previous assignment
        for row in range(self.life.rows):
            for col in range(self.life.cols):
                if self.life.curr_generation[row][col] == 1:
                    pygame.draw.rect( # рисуем прямоугольник
                        self.screen,
                        (0, 255, 0), # зеленый
                        (
                            col * self.cell_size, #  координата x, положение слева направо
                            row * self.cell_size, # координата y, положение сверху вниз
                            self.cell_size, # ширина прямоугольника
                            self.cell_size # высота прямоугольника
                        )
                    )
        

    def run(self) -> None:
        pygame.init()
        pygame.display.set_caption("Game of Life (Space - Pause, Click - Edit)")
        running = True
        paused = False  # Флаг паузы

        while running:
            for event in pygame.event.get():
                if event.type == QUIT:
                    running = False
                
                # Обработка паузы по нажатию Пробела
                elif event.type == KEYDOWN:
                    if event.key == K_SPACE:
                        paused = not paused
                
                # Обработка клика мышкой для редактирования (ТОЛЬКО на паузе)
                elif event.type == MOUSEBUTTONDOWN and paused:
                    if event.button == 1:  # Левая кнопка мыши
                        # Переводим пиксельные координаты клика в координаты сетки
                        col = event.pos[0] // self.cell_size
                        row = event.pos[1] // self.cell_size
                        
                        # Проверяем, что клик был в пределах поля
                        if 0 <= row < self.life.rows and 0 <= col < self.life.cols:
                            # Инвертируем состояние клетки: 1 -> 0, 0 -> 1
                            self.life.curr_generation[row][col] = 1 - self.life.curr_generation[row][col]
                            # Обновляем prev_generation, чтобы is_changing не сработал ложно после ручного изменения
                            self.life.prev_generation = [r[:] for r in self.life.curr_generation]

            # Если не на паузе и игра еще не закончилась, делаем шаг
            if not paused:
                if self.life.is_changing and not self.life.is_max_generations_exceeded:
                    self.life.step()

            # Отрисовка
            self.screen.fill((255, 255, 255))  # Белый фон
            self.draw_lines()
            self.draw_grid()
            
            # Если на паузе, можно вывести надпись
            if paused:
                font = pygame.font.SysFont(None, 24)
                text = font.render("PAUSED (Click to edit)", True, (255, 0, 0))
                self.screen.blit(text, (10, 10))

            pygame.display.flip()
            self.clock.tick(self.speed)
            
        pygame.quit()

        # Copy from previous assignment
        pass
