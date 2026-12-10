import random
import typing as tp

import pygame
from pygame.locals import *

Cell = tp.Tuple[int, int]
Cells = tp.List[int]
Grid = tp.List[Cells]


class GameOfLife:
    def __init__(
        self, width: int = 640, height: int = 480, cell_size: int = 10, speed: int = 10
    ) -> None:
        self.width = width 
        self.height = height
        self.cell_size = cell_size

        # Устанавливаем размер окна
        self.screen_size = width, height
        # Создание нового окна
        self.screen = pygame.display.set_mode(self.screen_size)

        # Вычисляем количество ячеек по вертикали и горизонтали
        self.cell_width = self.width // self.cell_size
        self.cell_height = self.height // self.cell_size

        # Скорость протекания игры
        self.speed = speed

    def draw_lines(self) -> None:
        """ Отрисовать сетку """
        for x in range(0, self.width, self.cell_size):
            pygame.draw.line(self.screen, pygame.Color("black"), (x, 0), (x, self.height))
        for y in range(0, self.height, self.cell_size):
            pygame.draw.line(self.screen, pygame.Color("black"), (0, y), (self.width, y))

    def run(self) -> None:
        """ Запустить игру """
        pygame.init()
        clock = pygame.time.Clock()
        pygame.display.set_caption("Game of Life")
        self.screen.fill(pygame.Color("white"))

        # PUT YOUR CODE HERE
        
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == QUIT:
                    running = False
            
            # Рисуем сетку и состояние клеток
            self.draw_lines()
            self.draw_grid()
            
            # Вычисляем следующее поколение и обновляем поле
            self.grid = self.get_next_generation()
            
            # Обновляем экран и держим нужный FPS
            pygame.display.flip()
            clock.tick(self.speed)
            
        pygame.quit()

if __name__ == '__main__':
    game = GameOfLife(640, 480, 20, 5)
    game.run()

    def create_grid(self, randomize: bool = False) -> Grid:
        """
        Создание списка клеток.

        Клетка считается живой, если ее значение равно 1, в противном случае клетка
        считается мертвой, то есть, ее значение равно 0.

        Parameters
        ----------
        randomize : bool
            Если значение истина, то создается матрица, где каждая клетка может
            быть равновероятно живой или мертвой, иначе все клетки создаются мертвыми.

        Returns
        ----------
        out : Grid
            Матрица клеток размером `cell_height` х `cell_width`. 
        """
        grid = []
        for _ in range(self.cell_height):
            row = []
            for _ in range(self.cell_width):
                # Если randomize=True, случайно выбираем 0 или 1. Иначе всегда 0.
                row.append(random.choice([0, 1]) if randomize else 0)
            grid.append(row)
        return grid
    

    def draw_grid(self) -> None:
        """
        Отрисовка списка клеток с закрашиванием их в соответствующе цвета.
        """
        for r in range(self.cell_height):
            for c in range(self.cell_width):
                # Переводим координаты клетки (строка, столбец) в пиксели (x, y)
                x = c * self.cell_size
                y = r * self.cell_size
                
                # Выбираем цвет: зеленый для живой (1), белый для мертвой (0)
                color = pygame.Color("green") if self.grid[r][c] == 1 else pygame.Color("white")
                
                # Рисуем прямоугольник. self.cell_size - 1 делает сетку аккуратнее, 
                # чтобы линии не перекрывались, но можно и просто self.cell_size
                pygame.draw.rect(self.screen, color, (x, y, self.cell_size, self.cell_size))        
        

    def get_neighbours(self, cell: Cell) -> Cells:
        """
        Вернуть список соседних клеток для клетки `cell`.

        Соседними считаются клетки по горизонтали, вертикали и диагоналям,
        то есть, во всех направлениях.

        Parameters
        ----------
        cell : Cell
            Клетка, для которой необходимо получить список соседей. Клетка
            представлена кортежем, содержащим ее координаты на игровом поле.

        Returns
        ----------
        out : Cells
            Список соседних клеток.
        """
        row, col = cell
        neighbours = []

        for i in range(row - 1, row + 2): # проходим по строкам вокруг клетки
            for j in range(col - 1, col + 2): # и по столбцам вокруг клетки
                if (i, j) == cell:
                    continue # исключаем саму клетку
                
                # Проверяем границы поля(чтоб не заходило за границы поля)
                if 0 <= i < len(self.grid) and 0 <= j < len(self.grid[0]):
                    neighbours.append((i, j)) # добавляем координаты

        return neighbours

    def get_next_generation(self) -> Grid:
        """
        Получить следующее поколение клеток.

        Returns
        ----------
        out : Grid
            Новое поколение клеток.
        """
        new_grid = []
        for r in range(self.cell_height):
            new_row = []
            for c in range(self.cell_width):
                # Считаем количество живых соседей
                neighbours = self.get_neighbours((r, c))
                alive_neighbours = sum(self.grid[nr][nc] for nr, nc in neighbours)
                
                # Применяем правила игры
                if self.grid[r][c] == 1:  # Клетка жива
                    if alive_neighbours in (2, 3):
                        new_row.append(1)  # Выживает
                    else:
                        new_row.append(0)  # Погибает от одиночества или перенаселения
                else:  # Клетка мертва
                    if alive_neighbours == 3:
                        new_row.append(1)  # Рождается новая жизнь
                    else:
                        new_row.append(0)  # Остается мертвой
            new_grid.append(new_row)
        return new_grid
