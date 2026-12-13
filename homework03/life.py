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
        self.rows, self.cols = size
        if self.rows < 1 or self.cols < 1:
            raise ValueError("Размеры поля должны быть положительными")
        self.prev_generation = self.create_grid()
        self.curr_generation = self.create_grid(randomize)
        self.max_generations = max_generations
        self.generations = 1

    def create_grid(self, randomize: bool = False) -> Grid:
        if randomize:
            return [[random.randint(0, 1) for _ in range(self.cols)] for _ in range(self.rows)]
        return [[0] * self.cols for _ in range(self.rows)]

    def get_neighbours(self, cell: Cell) -> Cells:
        row, col = cell
        neighbours = []
        for r in range(max(0, row - 1), min(self.rows, row + 2)):
            for c in range(max(0, col - 1), min(self.cols, col + 2)):
                if (r, c) != cell:
                    neighbours.append(self.curr_generation[r][c])
        return neighbours

    def get_next_generation(self) -> Grid:
        new_grid = self.create_grid()
        for row, line in enumerate(self.curr_generation):
            for col, alive in enumerate(line):
                count = sum(self.get_neighbours((row, col)))
                if count == 3 or (alive and count == 2):
                    new_grid[row][col] = 1
        return new_grid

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
        lines = pathlib.Path(filename).read_text(encoding="utf-8").strip().splitlines()
        if not lines or any(len(line) != len(lines[0]) or set(line) - {"0", "1"} for line in lines):
            raise ValueError("Ожидается прямоугольное поле из нулей и единиц")
        game = GameOfLife((len(lines), len(lines[0])), randomize=False)
        game.curr_generation = [[int(cell) for cell in line] for line in lines]
        return game

    def save(self, filename: tp.Union[str, pathlib.Path]) -> None:
        with pathlib.Path(filename).open("w", encoding="utf-8") as file:
            for row in self.curr_generation:
                file.write("".join(map(str, row)) + "\n")
