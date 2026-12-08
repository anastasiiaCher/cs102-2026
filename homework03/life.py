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
        """Создание списка клеток."""
        if randomize:
            return [[random.randint(0, 1) for _ in range(self.cols)] for _ in range(self.rows)]
        else:
            return [[0 for _ in range(self.cols)] for _ in range(self.rows)]

    def get_neighbours(self, cell: Cell) -> Cells:
        """Вернуть список соседних клеток для клетки `cell`."""
        row, col = cell
        neighbours = []
        for i in range(-1, 2):
            for j in range(-1, 2):
                if i == 0 and j == 0:
                    continue
                new_row, new_col = row + i, col + j
                if 0 <= new_row < self.rows and 0 <= new_col < self.cols:
                    neighbours.append(self.curr_generation[new_row][new_col])
        return neighbours

    def get_next_generation(self) -> Grid:
        """Получить следующее поколение клеток."""
        new_grid = []
        for i in range(self.rows):
            row = []
            for j in range(self.cols):
                neighbours = self.get_neighbours((i, j))
                alive_neighbours = sum(neighbours)

                if self.curr_generation[i][j] == 1:
                    # Если клетка жива: выживает при 2 или 3 соседях
                    row.append(1 if alive_neighbours in (2, 3) else 0)
                else:
                    # Если клетка мертва: рождается при ровно 3 соседях
                    row.append(1 if alive_neighbours == 3 else 0)
            new_grid.append(row)
        return new_grid

    def step(self) -> None:
        """Выполнить один шаг игры."""
        self.prev_generation = [row[:] for row in self.curr_generation]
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
        return self.curr_generation != self.prev_generation

    @staticmethod
    def from_file(filename: pathlib.Path) -> "GameOfLife":
        """Прочитать состояние клеток из указанного файла."""
        with open(filename, "r") as f:
            lines = f.read().strip().split("\n")

        rows = len(lines)
        cols = len(lines[0])

        life = GameOfLife((rows, cols), randomize=False)
        life.curr_generation = [[int(char) for char in line] for line in lines]
        return life

    def save(self, filename: pathlib.Path) -> None:
        """Сохранить текущее состояние клеток в указанный файл."""
        with open(filename, "w") as f:
            for row in self.curr_generation:
                f.write("".join(str(cell) for cell in row) + "\n")
