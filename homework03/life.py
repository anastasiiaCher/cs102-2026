import pathlib
import random

Cell = tuple[int, int]
Cells = list[int]
Grid = list[Cells]


class GameOfLife:
    def __init__(
        self,
        size: tuple[int, int],
        randomize: bool = True,
        max_generations: float | None = float("inf"),
    ) -> None:
        self.rows, self.cols = size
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
        for neighbour_row in range(max(0, row - 1), min(self.rows, row + 2)):
            for neighbour_col in range(max(0, col - 1), min(self.cols, col + 2)):
                if (neighbour_row, neighbour_col) != cell:
                    neighbours.append(self.curr_generation[neighbour_row][neighbour_col])
        return neighbours

    def get_next_generation(self) -> Grid:
        next_generation = self.create_grid()
        for row in range(self.rows):
            for col in range(self.cols):
                live_neighbours = sum(self.get_neighbours((row, col)))
                alive = self.curr_generation[row][col]
                if live_neighbours == 3 or (alive and live_neighbours == 2):
                    next_generation[row][col] = 1
        return next_generation

    def step(self) -> None:
        """
        Выполнить один шаг игры.
        """
        self.prev_generation = self.curr_generation
        self.curr_generation = self.get_next_generation()
        self.generations += 1

    @property
    def is_max_generations_exceeded(self) -> bool:
        """
        Не превысило ли текущее число поколений максимально допустимое.
        """
        return self.max_generations is not None and self.generations >= self.max_generations

    @property
    def is_changing(self) -> bool:
        """
        Изменилось ли состояние клеток с предыдущего шага.
        """
        return self.prev_generation != self.curr_generation

    @staticmethod
    def from_file(filename: pathlib.Path | str) -> "GameOfLife":
        """
        Прочитать состояние клеток из указанного файла.
        """
        lines = pathlib.Path(filename).read_text(encoding="utf-8").strip().splitlines()
        grid = [[int(cell) for cell in line] for line in lines]
        if not grid:
            raise ValueError("Файл пуст")
        life = GameOfLife((len(grid), len(grid[0])), randomize=False)
        life.curr_generation = grid
        return life

    def save(self, filename: pathlib.Path | str) -> None:
        """
        Сохранить текущее состояние клеток в указанный файл.
        """
        lines = ["".join(str(cell) for cell in row) for row in self.curr_generation]
        pathlib.Path(filename).write_text("\n".join(lines) + "\n", encoding="utf-8")
