"""
Методы связанные с логикой игры
"""

import pathlib
import random
import typing as tp

Cell = tp.Tuple[int, int]
Cells = tp.List[int]
Grid = tp.List[Cells]


class GameOfLife:
    """
    Класс с методами игры
    """

    def __init__(
        self,
        size: tp.Tuple[int, int],
        randomize: bool = True,
        max_generations: tp.Optional[float] = float("inf"),
    ) -> None:
        # Размер клеточного поля
        self.rows, self.cols = size
        # Предыдущее поколение клеток
        self.prev_generation = self.create_grid()
        # Текущее поколение клеток
        self.curr_generation = self.create_grid(randomize=randomize)
        # Максимальное число поколений
        self.max_generations = max_generations
        # Текущее число поколений
        self.generations = 1

    def create_grid(self, randomize: bool = False) -> Grid:
        """
        Создание списка клеток.
        """
        # Copy from previous assignment
        if randomize:
            return [[random.randint(0, 1) for _ in range(self.cols)] for _ in range(self.rows)]
        return [[0 for _ in range(self.cols)] for _ in range(self.rows)]

    def get_neighbours(self, cell: Cell) -> Cells:
        """
        Вернуть список соседних клеток для клетки `cell`.
        """
        # Copy from previous assignment
        r, c = cell
        neigh = []
        for dr in (-1, 0, 1):
            for dc in (-1, 0, 1):
                if dr == 0 and dc == 0:
                    continue  # саму клетку в соседей не включаем
                nr, nc = r + dr, c + dc
                # проверка, что не вышли за границы
                if 0 <= nr < self.rows and 0 <= nc < self.cols:
                    neigh.append(self.curr_generation[nr][nc])
        return neigh

    def get_next_generation(self) -> Grid:
        """
        Получить следующее поколение клеток.
        """
        # Copy from previous assignment
        new_grid = self.create_grid(randomize=False)  # создаем новое пустое поле
        for r in range(self.rows):
            for c in range(self.cols):
                live_neigh = sum(self.get_neighbours((r, c)))
                if self.curr_generation[r][c] == 1:
                    if live_neigh in (2, 3):  # клетка живая, соседей 2 или 3
                        new_grid[r][c] = 1  # клетка выживает
                else:
                    if live_neigh == 3:
                        new_grid[r][c] = 1  # рождается новая клетка
        return new_grid

    def step(self) -> None:
        """
        Выполнить один шаг игры.
        """
        self.prev_generation = self.curr_generation
        self.curr_generation = self.get_next_generation()
        self.generations += 1

    @property
    def is_max_generations_exceeded(self) -> bool:
        """
        Не превысило ли текущее число поколений максимально допустимое.
        """
        return self.max_generations is not None and self.generations >= self.max_generations

    @property
    def is_changing(self) -> bool:
        """
        Изменилось ли состояние клеток с предыдущего шага.
        """
        return self.prev_generation != self.curr_generation

    @staticmethod
    def from_file(filename: pathlib.Path) -> "GameOfLife":
        """
        Прочитать состояние клеток из указанного файла.
        """
        with filename.open("r", encoding="utf-8") as file:
            grid = [list(map(int, line.split())) for line in file]
        game = GameOfLife((len(grid), len(grid[0])), randomize=False)
        game.curr_generation = grid
        return game

    def save(self, filename: pathlib.Path) -> None:
        """
        Сохранить текущее состояние клеток в указанный файл.
        """
        with open(filename, "w", encoding="utf-8") as file:
            for row in self.curr_generation:
                file.write("".join(map(str, row)) + "\n")
