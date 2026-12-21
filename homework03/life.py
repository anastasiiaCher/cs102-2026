import pathlib
import random

Cell = tuple[int, int]
Cells = list[int]
Grid = list[Cells]


def make_grid(rows: int, cols: int, randomize: bool) -> Grid:
    return [[random.randint(0, 1) if randomize else 0 for _ in range(cols)] for _ in range(rows)]


def neighbours(grid: Grid, cell: Cell) -> Cells:
    row, col = cell
    return [
        grid[i][j]
        for i in range(max(0, row - 1), min(len(grid), row + 2))
        for j in range(max(0, col - 1), min(len(grid[i]), col + 2))
        if (i, j) != cell
    ]


def next_generation(grid: Grid) -> Grid:
    result = []
    for row, cells in enumerate(grid):
        new_row = []
        for col, alive in enumerate(cells):
            count = sum(neighbours(grid, (row, col)))
            new_row.append(int(count == 3 or (count == 2 and alive == 1)))
        result.append(new_row)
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
        return neighbours(self.curr_generation, cell)

    def get_next_generation(self) -> Grid:
        return next_generation(self.curr_generation)

    def step(self) -> None:
        new_generation = self.get_next_generation()
        self.prev_generation = self.curr_generation
        self.curr_generation = new_generation
        self.generations += 1

    @property
    def is_max_generations_exceeded(self) -> bool:
        return self.max_generations is not None and self.generations >= self.max_generations

    @property
    def is_changing(self) -> bool:
        return self.curr_generation != self.prev_generation

    @staticmethod
    def from_file(filename: str | pathlib.Path) -> "GameOfLife":
        content = pathlib.Path(filename).read_text(encoding="utf-8")
        lines = content.strip("\r\n").splitlines()
        if not lines or not lines[0]:
            raise ValueError("Файл с полем пуст")
        cols = len(lines[0])
        if any(len(line) != cols or any(cell not in "01" for cell in line) for line in lines):
            raise ValueError("Поле должно быть прямоугольным и состоять из 0 и 1")

        life = GameOfLife((len(lines), cols), randomize=False)
        life.curr_generation = [[int(cell) for cell in line] for line in lines]
        return life

    def save(self, filename: str | pathlib.Path) -> None:
        lines = ["".join(str(cell) for cell in row) for row in self.curr_generation]
        pathlib.Path(filename).write_text("\n".join(lines) + "\n", encoding="utf-8")
