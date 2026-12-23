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
        grid = []
        for _ in range(self.rows):
            row = []
            for _ in range(self.cols):
                row.append(random.randint(0, 1) if randomize else 0)
            grid.append(row)
        return grid

    def get_neighbours(self, cell: Cell) -> Cells:
        row, col = cell
        neighbours = []
        for dr in range(-1, 2):
            for dc in range(-1, 2):
                if dr == 0 and dc == 0:
                    continue
                r, c = row + dr, col + dc
                if 0 <= r < self.rows and 0 <= c < self.cols:
                    neighbours.append(self.curr_generation[r][c])
        return neighbours

    def get_next_generation(self) -> Grid:
        new_grid = self.create_grid()
        for row in range(self.rows):
            for col in range(self.cols):
                alive_neighbours = sum(self.get_neighbours((row, col)))
                alive = self.curr_generation[row][col] == 1
                if alive_neighbours == 3 or (alive and alive_neighbours == 2):
                    new_grid[row][col] = 1
        return new_grid

    def step(self) -> None:
        """Выполнить один шаг игры."""
        self.prev_generation = self.curr_generation
        self.curr_generation = self.get_next_generation()
        self.generations += 1

    @property
    def is_max_generations_exceeded(self) -> bool:
        return self.max_generations is not None and self.generations >= self.max_generations

    @property
    def is_changing(self) -> bool:
        return self.prev_generation != self.curr_generation

    @staticmethod
    def from_file(filename: tp.Union[str, pathlib.Path]) -> "GameOfLife":
        """Прочитать поле из текстового файла."""
        text = pathlib.Path(filename).read_text(encoding="utf-8")
        lines = [line.strip() for line in text.splitlines() if line.strip()]
        if not lines:
            raise ValueError("The grid is empty")
        cols = len(lines[0])
        if any(len(line) != cols or any(cell not in "01" for cell in line) for line in lines):
            raise ValueError("The grid must be rectangular and contain only 0 and 1")
        life = GameOfLife((len(lines), cols), randomize=False)
        life.curr_generation = [[int(cell) for cell in line] for line in lines]
        return life

    def save(self, filename: tp.Union[str, pathlib.Path]) -> None:
        """Сохранить поле: одна строка файла — одна строка матрицы."""
        with pathlib.Path(filename).open("w", encoding="utf-8") as file:
            for row in self.curr_generation:
                file.write("".join(str(cell) for cell in row) + "\n")
