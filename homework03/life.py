import copy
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
        matrix = [
            [random.randint(0, randomize) for _ in range(0, self.cols)]
            for _ in range(0, self.rows)
        ]
        return matrix

    def get_neighbours(self, cell: Cell) -> Cells:
        neighbors = []
        directions = [
            (-1, -1),
            (-1, 0),
            (-1, 1),
            (0, -1),
            (0, 1),
            (1, -1),
            (1, 0),
            (1, 1),
        ]
        for x, y in directions:
            nx, ny = cell[0] + x, cell[1] + y
            if 0 <= nx < self.cols and 0 <= ny < self.rows:
                neighbors.append(self.curr_generation[ny][nx])

        return neighbors

    def get_next_generation(self) -> Grid:
        old_grid = self.curr_generation
        new_grid = copy.deepcopy(old_grid)

        for i in range(self.rows):
            for j in range(self.cols):
                nbhd = self.get_neighbours((j, i))
                cnt = sum(nbhd)

                if old_grid[i][j] == 0:
                    if cnt == 3:
                        new_grid[i][j] = 1
                else:
                    if 2 <= cnt <= 3:
                        new_grid[i][j] = 1
                    else:
                        new_grid[i][j] = 0
        return new_grid

    def step(self) -> None:
        self.prev_generation = self.curr_generation
        self.curr_generation = self.get_next_generation()
        self.generations += 1

    @property
    def is_max_generations_exceeded(self) -> bool:
        if self.max_generations is None:
            return False
        return self.generations > self.max_generations

    @property
    def is_changing(self) -> bool:
        return self.curr_generation != self.prev_generation

    @staticmethod
    def from_file(filename: pathlib.Path) -> "GameOfLife":
        with open(filename, "r") as file:
            grid = []
            for line in file:
                grid.append(list(map(int, line.strip())))
        game = GameOfLife((len(grid), len(grid[0])), randomize=False)
        game.curr_generation = grid
        game.prev_generation = copy.deepcopy(grid)
        return game

    def save(self, filename: pathlib.Path) -> None:
        with open(filename, "w") as file:
            for row in self.curr_generation:
                file.write("".join(map(str, row)) + "\n")
