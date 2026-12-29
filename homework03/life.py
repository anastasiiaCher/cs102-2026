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
        max_generations: tp.Optional[float] = None,
    ) -> None:
        self.rows, self.cols = size
        self.prev_generation = self.create_grid()
        self.curr_generation = self.create_grid(randomize=randomize)
        self.max_generations = max_generations
        self.generations = 1

    def create_grid(self, randomize: bool = False) -> Grid:
        if randomize:
            return [[random.randint(0, 1) for _ in range(self.cols)] for _ in range(self.rows)]
        return [[0] * self.cols for _ in range(self.rows)]

    def get_neighbours(self, cell: Cell) -> Cells:
        row, col = cell
        return [
            self.curr_generation[neighbour_row][neighbour_col]
            for neighbour_row in range(max(0, row - 1), min(self.rows, row + 2))
            for neighbour_col in range(max(0, col - 1), min(self.cols, col + 2))
            if (neighbour_row, neighbour_col) != cell
        ]

    def get_next_generation(self) -> Grid:
        next_generation = self.create_grid()
        for row in range(self.rows):
            for col in range(self.cols):
                neighbours = sum(self.get_neighbours((row, col)))
                alive = self.curr_generation[row][col] == 1
                next_generation[row][col] = int(neighbours == 3 or (neighbours == 2 and alive))
        return next_generation

    def step(self) -> None:
        if self.is_max_generations_exceeded:
            return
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
    def from_file(filename: tp.Union[str, pathlib.Path]) -> "GameOfLife":
        rows = pathlib.Path(filename).read_text(encoding="utf-8").strip().splitlines()
        if not rows or any(len(row) != len(rows[0]) or set(row) - {"0", "1"} for row in rows):
            raise ValueError("Поле должно быть прямоугольным и содержать только 0 и 1")

        life = GameOfLife((len(rows), len(rows[0])), randomize=False)
        life.curr_generation = [[int(cell) for cell in row] for row in rows]
        return life

    def save(self, filename: tp.Union[str, pathlib.Path]) -> None:
        rows = ["".join(map(str, row)) for row in self.curr_generation]
        pathlib.Path(filename).write_text("\n".join(rows) + "\n", encoding="utf-8")
