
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
        max_generations: tp.Optional[int] = None,
    ) -> None:
        self.rows, self.cols = size

        self.prev_generation = self.create_grid()
        self.curr_generation = self.create_grid(randomize=randomize)

        self.max_generations = max_generations
        self.generations = 1

    def create_grid(self, randomize: bool = False) -> Grid:
        grid = []

        for i in range(self.rows):
            row = []

            for j in range(self.cols):
                if randomize:
                    cell = random.randint(0, 1)
                else:
                    cell = 0

                row.append(cell)

            grid.append(row)

        return grid

    def get_neighbours(self, cell: Cell) -> Cells:
        row, col = cell
        neighbours = []

        for i in range(row - 1, row + 2):
            for j in range(col - 1, col + 2):

                #не учитываем саму клетку
                if i == row and j == col:
                    continue

                #проверка что сосед находится внутри поля
                if 0 <= i < self.rows and 0 <= j < self.cols:
                    neighbours.append(self.curr_generation[i][j])

        return neighbours

    def get_next_generation(self) -> Grid:
        new_grid = self.create_grid()

        for i in range(self.rows):
            for j in range(self.cols):

                neighbours = self.get_neighbours((i, j))
                alive = sum(neighbours)

                if self.curr_generation[i][j] == 1:
                    if alive == 2 or alive == 3:
                        new_grid[i][j] = 1
                    else:
                        new_grid[i][j] = 0
                else:
                    if alive == 3:
                        new_grid[i][j] = 1

        return new_grid

    def step(self) -> None:
        self.prev_generation = [
            row.copy() for row in self.curr_generation
        ]

        self.curr_generation = self.get_next_generation()
        self.generations += 1

    @property
    def is_max_generations_exceeded(self) -> bool:
        if self.max_generations is None:
            return False
        return self.generations >= self.max_generations

    @property
    def is_changing(self) -> bool:
        return self.curr_generation != self.prev_generation

    @staticmethod
    def from_file(filename: pathlib.Path) -> "GameOfLife":
        with open(filename, "r") as file:
            grid = [
                [int(cell) for cell in line.strip()]
                for line in file
                if line.strip()
            ]

        rows = len(grid)
        cols = len(grid[0])

        life = GameOfLife((rows, cols), randomize=False)
        life.curr_generation = grid

        return life

    def save(self, filename: pathlib.Path) -> None:
        with open(filename, "w") as file:
            for row in self.curr_generation:
                file.write("".join(map(str, row)) + "\n")