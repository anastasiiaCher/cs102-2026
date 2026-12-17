import pathlib
import random
import typing as tp

Cell = tp.Tuple[int, int]
Cells = tp.List[int]
Grid = tp.List[Cells]


class GameOfLife:
    """Логика игры «Жизнь» без какого-либо интерфейса."""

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
        """Создать матрицу `rows` x `cols` (случайную или из нулей)."""
        if randomize:
            return [
                [random.randint(0, 1) for _ in range(self.cols)]
                for _ in range(self.rows)
            ]
        return [[0] * self.cols for _ in range(self.rows)]

    def get_neighbours(self, cell: Cell) -> Cells:
        """Вернуть значения восьми соседей клетки `cell` (за границами поля — не учитываются)."""
        row, col = cell
        neighbours = []
        for dr in (-1, 0, 1):
            for dc in (-1, 0, 1):
                if dr == 0 and dc == 0:
                    continue
                r, c = row + dr, col + dc
                if 0 <= r < self.rows and 0 <= c < self.cols:
                    neighbours.append(self.curr_generation[r][c])
        return neighbours

    def get_next_generation(self) -> Grid:
        """Вычислить следующее поколение, не изменяя текущее."""
        new_grid = self.create_grid()
        for i in range(self.rows):
            for j in range(self.cols):
                alive = sum(self.get_neighbours((i, j)))
                if self.curr_generation[i][j]:
                    new_grid[i][j] = 1 if alive in (2, 3) else 0
                else:
                    new_grid[i][j] = 1 if alive == 3 else 0
        return new_grid

    def step(self) -> None:
        """Выполнить один шаг игры."""
        self.prev_generation = self.curr_generation
        self.curr_generation = self.get_next_generation()
        self.generations += 1

    def toggle_cell(self, row: int, col: int) -> None:
        """Инвертировать состояние клетки (если она в пределах поля)."""
        if 0 <= row < self.rows and 0 <= col < self.cols:
            self.curr_generation[row][col] ^= 1

    @property
    def is_max_generations_exceeded(self) -> bool:
        """Не превысило ли текущее число поколений максимально допустимое."""
        if self.max_generations is None:
            return False
        return self.generations >= self.max_generations

    @property
    def is_changing(self) -> bool:
        """Изменилось ли состояние клеток с предыдущего шага."""
        return self.prev_generation != self.curr_generation

    @staticmethod
    def from_file(filename: pathlib.Path) -> "GameOfLife":
        """Прочитать состояние клеток из файла (строки из 0 и 1)."""
        with open(filename, encoding="utf-8") as f:
            grid = [[int(ch) for ch in line.strip()] for line in f if line.strip()]
        if not grid or any(len(r) != len(grid[0]) for r in grid):
            raise ValueError("Файл должен содержать прямоугольную матрицу из 0 и 1")
        life = GameOfLife((len(grid), len(grid[0])), randomize=False)
        life.curr_generation = grid
        return life

    def save(self, filename: pathlib.Path) -> None:
        """Сохранить текущее состояние клеток в файл."""
        with open(filename, "w", encoding="utf-8") as f:
            for row in self.curr_generation:
                f.write("".join(map(str, row)) + "\n")
