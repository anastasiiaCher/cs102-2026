import pathlib
import random
import typing as tp

Cell = tp.Tuple[int, int]
Cells = tp.List[int]
Grid = tp.List[Cells]


class GameOfLife:
    def __init__(
        self, size: tp.Tuple[int, int], randomize: bool = True, max_generations: tp.Optional[int] = None
    ) -> None:
        self.rows, self.cols = size
        self.prev_generation = self.create_grid()
        self.curr_generation = self.create_grid(randomize)
        self.max_generations = max_generations
        self.generations = 1

    def create_grid(self, randomize: bool = False) -> Grid:
        return [[random.randint(0, 1) if randomize else 0 for _ in range(self.cols)] for _ in range(self.rows)]

    def get_neighbours(self, cell: Cell) -> Cells:
        row, col = cell
        return [
            self.curr_generation[y][x]
            for y in range(max(0, row - 1), min(self.rows, row + 2))
            for x in range(max(0, col - 1), min(self.cols, col + 2))
            if (y, x) != cell
        ]

    def get_next_generation(self) -> Grid:
        result = self.create_grid()
        for row, cells in enumerate(self.curr_generation):
            for col, alive in enumerate(cells):
                count = sum(self.get_neighbours((row, col)))
                result[row][col] = int(count == 3 or (count == 2 and alive == 1))
        return result

    def step(self) -> None:
        self.prev_generation, self.curr_generation = self.curr_generation, self.get_next_generation()
        self.generations += 1

    @property
    def is_max_generations_exceeded(self) -> bool:
        return self.max_generations is not None and self.generations >= self.max_generations

    @property
    def is_changing(self) -> bool:
        return self.curr_generation != self.prev_generation

    @staticmethod
    def from_file(filename: tp.Union[str, pathlib.Path]) -> "GameOfLife":
        lines = pathlib.Path(filename).read_text(encoding="utf-8").strip().splitlines()
        if not lines or any(len(line) != len(lines[0]) or set(line) - {"0", "1"} for line in lines):
            raise ValueError("Ожидается прямоугольное поле из нулей и единиц.")
        game = GameOfLife((len(lines), len(lines[0])), randomize=False)
        game.curr_generation = [list(map(int, line)) for line in lines]
        return game

    def save(self, filename: tp.Union[str, pathlib.Path]) -> None:
        lines = ["".join(map(str, row)) for row in self.curr_generation]
        pathlib.Path(filename).write_text("\n".join(lines) + "\n", encoding="utf-8")
