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
        self.prev_generation = self.create_grid()
        self.curr_generation = self.create_grid(randomize=randomize)
        self.max_generations = max_generations
        self.generations = 1

    def create_grid(self, randomize: bool = False) -> Grid:
        return [
            [
                random.randint(0, 1) if randomize else 0
                for _ in range(self.cols)
            ]
            for _ in range(self.rows)
        ]

    def get_neighbours(self, cell: Cell) -> Cells:
        row, col = cell
        neighbours = []

        for dr in range(-1, 2):
            for dc in range(-1, 2):
                if dr == 0 and dc == 0:
                    continue

                r = row + dr
                c = col + dc

                if 0 <= r < self.rows and 0 <= c < self.cols:
                    neighbours.append(self.curr_generation[r][c])

        return neighbours

    def get_next_generation(self) -> Grid:
        new_grid = self.create_grid()

        for row in range(self.rows):
            for col in range(self.cols):
                neighbours = sum(self.get_neighbours((row, col)))

                if self.curr_generation[row][col] == 1:
                    if neighbours in (2, 3):
                        new_grid[row][col] = 1
                elif neighbours == 3:
                    new_grid[row][col] = 1

        return new_grid

    def step(self) -> None:
        self.prev_generation = self.curr_generation
        self.curr_generation = self.get_next_generation()
        self.generations += 1

    @property
    def is_max_generations_exceeded(self) -> bool:
        return (
            self.max_generations is not None
            and self.generations >= self.max_generations
        )

    @property
    def is_changing(self) -> bool:
        return self.prev_generation != self.curr_generation

    @staticmethod
    def from_file(filename: pathlib.Path) -> "GameOfLife":
        lines = pathlib.Path(filename).read_text().splitlines()
        grid = [
            [int(cell) for cell in line.strip()]
            for line in lines if line.strip()
        ]

        if not grid or any(
            len(row) != len(grid[0]) for row in grid
        ):
            raise ValueError("Invalid grid size")

        if any(cell not in (0, 1) for row in grid for cell in row):
            raise ValueError("Invalid cell value")

        life = GameOfLife(
            (len(grid), len(grid[0])),
            randomize=False
        )
        life.curr_generation = grid
        return life

    def save(self, filename: pathlib.Path) -> None:
        text = "\n".join(
            "".join(str(cell) for cell in row)
            for row in self.curr_generation
        )
        pathlib.Path(filename).write_text(text + "\n")
