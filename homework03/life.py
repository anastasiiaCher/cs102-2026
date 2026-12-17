import pathlib
import random
import typing as tp


Cell = tp.Tuple[int, int]
Cells = tp.List[Cell]
Grid = tp.List[tp.List[int]]


class GameOfLife:
    def __init__(
        self,
        size: tp.Tuple[int, int],
        randomize: bool = True,
        max_generations: tp.Optional[int] = None,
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
        grid: Grid = []

        for _ in range(self.rows):
            row = []
            for _ in range(self.cols):
                row.append(random.randint(0, 1) if randomize else 0)
            grid.append(row)

        return grid

    def get_neighbours(self, cell: Cell) -> Cells:
        row, col = cell
        neighbours: Cells = []

        for dr in (-1, 0, 1):
            for dc in (-1, 0, 1):
                if dr == 0 and dc == 0:
                    continue

                r, c = row + dr, col + dc
                if 0 <= r < self.rows and 0 <= c < self.cols:
                    neighbours.append((r, c))

        return neighbours

    def get_next_generation(self) -> Grid:
        new_grid: Grid = [[0] * self.cols for _ in range(self.rows)]

        for row in range(self.rows):
            for col in range(self.cols):
                alive_neighbours = sum(
                    self.curr_generation[r][c]
                    for r, c in self.get_neighbours((row, col))
                )

                if self.curr_generation[row][col] == 1:
                    new_grid[row][col] = 1 if alive_neighbours in (2, 3) else 0
                else:
                    new_grid[row][col] = 1 if alive_neighbours == 3 else 0

        return new_grid

    def step(self) -> None:
        """
        Выполнить один шаг игры.
        """
        self.prev_generation = [row[:] for row in self.curr_generation]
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
        with open(filename, "r", encoding="utf-8") as f:
            lines = [line.strip() for line in f.read().splitlines() if line.strip()]

        if not lines:
            return GameOfLife((0, 0), randomize=False)

        size = (len(lines), len(lines[0]))
        life = GameOfLife(size, randomize=False)
        life.curr_generation = [
            [int(char) for char in line]
            for line in lines
        ]
        return life

    def save(self, filename: pathlib.Path) -> None:
        """
        Сохранить текущее состояние клеток в указанный файл.
        """
        with open(filename, "w", encoding="utf-8") as f:
            for row in self.curr_generation:
                f.write("".join(map(str, row)) + "\n")
