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
        # Copy from previous assignment
        return [[random.randint(0, 1) if randomize else 0
                 for _ in range(self.cols)] for _ in range(self.rows)]

    def get_neighbours(self, cell: Cell) -> Cells:
        # Copy from previous assignment
        row, col = cell
        neighbours = []
        for near_row in range(max(0, row - 1), min(self.rows, row + 2)):
            for near_col in range(max(0, col - 1), min(self.cols, col + 2)):
                if (near_row, near_col) != cell:
                    neighbours.append(self.curr_generation[near_row][near_col])
        return neighbours

    def get_next_generation(self) -> Grid:
        # Copy from previous assignment
        generation = self.create_grid()
        for row in range(self.rows):
            for col in range(self.cols):
                neighbours = sum(self.get_neighbours((row, col)))
                alive = self.curr_generation[row][col] == 1
                generation[row][col] = int(neighbours == 3 or (alive and neighbours == 2))
        return generation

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
        return self.curr_generation != self.prev_generation

    @staticmethod
    def from_file(filename: pathlib.Path) -> "GameOfLife":
        """
        Прочитать состояние клеток из указанного файла.
        """
        lines = pathlib.Path(filename).read_text(encoding="utf-8").splitlines()
        if not lines or not lines[0]:
            raise ValueError("Empty grid")
        width = len(lines[0])
        if any(len(line) != width or set(line) - {"0", "1"} for line in lines):
            raise ValueError("Invalid grid")
        game = GameOfLife((len(lines), width), randomize=False)
        game.curr_generation = [[int(cell) for cell in line] for line in lines]
        return game

    def save(self, filename: pathlib.Path) -> None:
        """
        Сохранить текущее состояние клеток в указанный файл.
        """
        lines = ["".join(str(cell) for cell in row) for row in self.curr_generation]
        pathlib.Path(filename).write_text("\n".join(lines) + "\n", encoding="utf-8")
