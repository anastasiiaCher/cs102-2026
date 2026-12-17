import pathlib
import random

Cell = tuple[int, int]
Cells = list[int]
Grid = list[Cells]


def make_grid(rows: int, cols: int, randomize: bool = False) -> Grid:
    """Создать клетки с независимыми строками."""
    return [[random.randint(0, 1) if randomize else 0 for _ in range(cols)] for _ in range(rows)]


def get_neighbour_states(grid: Grid, cell: Cell) -> Cells:
    """Вернуть значения соседей в пределах поля."""
    row, col = cell
    neighbours = []
    for near_row in range(max(0, row - 1), min(len(grid), row + 2)):
        for near_col in range(max(0, col - 1), min(len(grid[near_row]), col + 2)):
            if (near_row, near_col) != cell:
                neighbours.append(grid[near_row][near_col])
    return neighbours


def next_generation(grid: Grid) -> Grid:
    """Вычислить новое поле, читая все состояния из старого."""
    result = []
    for row_index, row in enumerate(grid):
        next_row = []
        for col_index, alive in enumerate(row):
            neighbours = sum(get_neighbour_states(grid, (row_index, col_index)))
            next_row.append(int(neighbours == 3 or (alive == 1 and neighbours == 2)))
        result.append(next_row)
    return result


class GameOfLife:
    def __init__(
        self,
        size: tuple[int, int],
        randomize: bool = True,
        max_generations: int | None = None,
    ) -> None:
        self.rows, self.cols = size
        self.prev_generation = self.create_grid()
        self.curr_generation = self.create_grid(randomize=randomize)
        self.max_generations = max_generations
        self.generations = 1

    def create_grid(self, randomize: bool = False) -> Grid:
        return make_grid(self.rows, self.cols, randomize)

    def get_neighbours(self, cell: Cell) -> Cells:
        return get_neighbour_states(self.curr_generation, cell)

    def get_next_generation(self) -> Grid:
        return next_generation(self.curr_generation)

    def step(self) -> None:
        """Сохранить прежнее поле и перейти на одно поколение вперёд."""
        self.prev_generation = self.curr_generation
        self.curr_generation = self.get_next_generation()
        self.generations += 1

    @property
    def is_max_generations_exceeded(self) -> bool:
        return self.max_generations is not None and self.generations >= self.max_generations

    @property
    def is_changing(self) -> bool:
        return self.curr_generation != self.prev_generation

    @staticmethod
    def from_file(filename: str | pathlib.Path) -> "GameOfLife":
        """Загрузить прямоугольное поле из строк нулей и единиц."""
        rows = pathlib.Path(filename).read_text(encoding="utf-8").strip().splitlines()
        if not rows or not rows[0] or any(len(row) != len(rows[0]) or set(row) - {"0", "1"} for row in rows):
            raise ValueError("Ожидается непустое прямоугольное поле из 0 и 1")

        life = GameOfLife((len(rows), len(rows[0])), randomize=False)
        life.curr_generation = [[int(cell) for cell in row] for row in rows]
        return life

    def save(self, filename: str | pathlib.Path) -> None:
        """Сохранить по одной строке клеток на строку файла."""
        rows = ["".join(map(str, row)) for row in self.curr_generation]
        pathlib.Path(filename).write_text("\n".join(rows) + "\n", encoding="utf-8")
