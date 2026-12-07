import pygame
from pygame.locals import *
import random
import pathlib
import typing as tp

# Типы для удобства (возможно, они уже есть в шаблоне)
Grid = tp.List[tp.List[int]]
Cell = tp.Tuple[int, int]
Cells = tp.List[Cell]

class GameOfLife:
    def __init__(self, size: tp.Tuple[int, int], randomize: bool = True, 
max_generations: tp.Optional[int] = None) -> None:
        self.rows, self.cols = size
        self.prev_generation = self.create_grid()
        self.curr_generation = self.create_grid(randomize=randomize)
        self.max_generations = max_generations
        self.generations = 1

    def create_grid(self, randomize: bool = False) -> Grid:
        # 1. Создание матрицы (0 - мертвые, 1 - живые)
        if randomize:
            return [[random.choice([0, 1]) for _ in range(self.cols)] for 
_ in range(self.rows)]
        else:
            return [[0 for _ in range(self.cols)] for _ in 
range(self.rows)]

    def get_neighbours(self, cell: Cell) -> Cells:
        # 2. Поиск соседей (поле-тор, выходим за край - появляемся с 
другой стороны)
        r, c = cell
        neighbours = []
        for dr in [-1, 0, 1]:
            for dc in [-1, 0, 1]:
                if dr == 0 and dc == 0:
                    continue
                nr = (r + dr) % self.rows
                nc = (c + dc) % self.cols
                neighbours.append((nr, nc))
        return neighbours

    def get_next_generation(self) -> Grid:
        # 3. Логика Конвея (считаем соседей и применяем правила)
        new_grid = [[0 for _ in range(self.cols)] for _ in 
range(self.rows)]
        for r in range(self.rows):
            for c in range(self.cols):
                alive_neighbours = sum(self.curr_generation[nr][nc] for 
nr, nc in self.get_neighbours((r, c)))
                
                if self.curr_generation[r][c] == 1:
                    if alive_neighbours in (2, 3):
                        new_grid[r][c] = 1
                else:
                    if alive_neighbours == 3:
                        new_grid[r][c] = 1
        return new_grid

    def draw_grid(self, screen: pygame.Surface, cell_size: int) -> None:
        # 4. Отрисовка (пиксели в зависимости от 0 или 1)
        for r in range(self.rows):
            for c in range(self.cols):
                color = pygame.Color('green') if 
self.curr_generation[r][c] else pygame.Color('white')
                pygame.draw.rect(screen, color, (c * cell_size, r * 
cell_size, cell_size, cell_size))

    def step(self) -> None:
        # 5. Шаг игры
        self.prev_generation = self.curr_generation
        self.curr_generation = self.get_next_generation()
        self.generations += 1

    @property
    def is_max_generations_exceeded(self) -> bool:
        # 6. Проверка лимита поколений
        if self.max_generations is None:
            return False
        return self.generations >= self.max_generations

    @property
    def is_changing(self) -> bool:
        # 7. Изменилось ли поле
        return self.prev_generation != self.curr_generation

    @staticmethod
    def from_file(filename: pathlib.Path) -> 'GameOfLife':
        # 8. Загрузка из файла (пропустите, если требуется только логика)
        with open(filename, 'r') as f:
            lines = f.readlines()
        grid = [[int(x) for x in line.split()] for line in lines]
        game = GameOfLife((len(grid), len(grid[0])), randomize=False)
        game.curr_generation = grid
        return game

    def save(self, filename: pathlib.Path) -> None:
        # 9. Сохранение в файл
        with open(filename, 'w') as f:
            for row in self.curr_generation:
                f.write(" ".join(map(str, row)) + "\n")
