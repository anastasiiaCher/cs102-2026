import pathlib
import random
import typing as tp

Cell = tp.Tuple[int, int]
Cells = tp.List[int]
Grid = tp.List[Cells]


class GameOfLife:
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
        if randomize:
            return [[random.randint(0, 1) for _ in range(self.cols)] for _ in range(self.rows)]
        return [[0 for _ in range(self.cols)] for _ in range(self.rows)]

    def get_neighbours(self, cell: Cell) -> Cells:
        r, c = cell
        neighbours = []
        for dr in (-1, 0, 1):
            for dc in (-1, 0, 1):
                if dr == 0 and dc == 0:
                    continue
                nr, nc = r + dr, c + dc
                if 0 <= nr < self.rows and 0 <= nc < self.cols:
                    neighbours.append(self.curr_generation[nr][nc])
        return neighbours

    def get_next_generation(self) -> Grid:
        new_grid = [[0 for _ in range(self.cols)] for _ in range(self.rows)]
        for r in range(self.rows):
            for c in range(self.cols):
                # Считаем количество живых соседей
                live_neighbours = sum(self.get_neighbours((r, c)))

                if self.curr_generation[r][c] == 1:
                    # Правило выживания: 2 или 3 соседа
                    new_grid[r][c] = 1 if live_neighbours in (2, 3) else 0
                else:
                    # Правило рождения: ровно 3 соседа
                    new_grid[r][c] = 1 if live_neighbours == 3 else 0
        return new_grid

    def step(self) -> None:
        """Выполнить один шаг игры."""
        self.prev_generation = self.curr_generation
        self.curr_generation = self.get_next_generation()
        self.generations += 1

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
        """Прочитать состояние клеток из указанного файла."""
        with open(filename, "r") as f:
            lines = [line.strip() for line in f if line.strip()]

        rows, cols = len(lines), len(lines[0])
        life = GameOfLife((rows, cols), randomize=False)
        life.curr_generation = [[int(char) for char in line] for line in lines]
        return life

    def save(self, filename: pathlib.Path) -> None:
        """Сохранить текущее состояние клеток в указанный файл."""
        with open(filename, "w") as f:
            for row in self.curr_generation:
                f.write("".join(str(cell) for cell in row) + "\n")
