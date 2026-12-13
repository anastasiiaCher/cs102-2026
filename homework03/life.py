"""
Бизнес-логика игры в жизнь.
"""

import pathlib
import random
import typing as tp

Cell = tp.Tuple[int, int]
Cells = tp.List[int]
Grid = tp.List[Cells]


class GameOfLife:
    """
    Класс для игры в жизнь
    """

    def __init__(
        self,
        size: tp.Tuple[int, int],
        randomize: bool = True,
        max_generations: tp.Optional[float | int] = float("inf"),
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
        self.generations: int = 1

    def create_grid(self, randomize: bool = False) -> Grid:
        """Создать сетку"""
        return [
            [0 if not randomize else random.randint(0, 1) for _ in range(self.cols)]
            for _ in range(self.rows)
        ]

    def get_neighbours(self, cell: Cell) -> Cells:
        """Получить соседей"""
        row, col = cell
        neighbours = []
        for r in range(row - 1, row + 2):
            for c in range(col - 1, col + 2):
                if (r, c) != (row, col) and 0 <= r < self.rows and 0 <= c < self.cols:
                    neighbours.append(self.curr_generation[r][c])
        return neighbours

    def get_next_generation(self) -> Grid:
        """Получить следующее поколение"""
        new_grid = self.create_grid(randomize=False)
        for row in range(self.rows):
            for col in range(self.cols):
                alive_neighbours = sum(self.get_neighbours((row, col)))
                if self.curr_generation[row][col] == 1:
                    new_grid[row][col] = 1 if alive_neighbours in (2, 3) else 0
                else:
                    new_grid[row][col] = 1 if alive_neighbours == 3 else 0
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
        if self.max_generations is None:
            return False
        return self.generations >= self.max_generations

    @property
    def is_changing(self) -> bool:
        """
        Изменилось ли состояние клеток с предыдущего шага.
        """
        return self.curr_generation != self.prev_generation

    @staticmethod
    def from_file(filename: pathlib.Path) -> "GameOfLife":
        """
        Прочитать состояние клеток из указанного файла.
        """
        with open(filename, "r", encoding="utf-8") as file:
            grid = [
                [int(char) for char in line.strip()] for line in file if line.strip()
            ]

        rows = len(grid)
        cols = len(grid[0]) if rows > 0 else 0

        game = GameOfLife((rows, cols), randomize=False)
        game.curr_generation = grid
        return game

    def save(self, filename: pathlib.Path) -> None:
        """
        Сохранить текущее состояние клеток в указанный файл.
        """
        with open(filename, "w", encoding="utf-8") as file:
            for row in self.curr_generation:
                file.write("".join(str(cell) for cell in row) + "\n")
