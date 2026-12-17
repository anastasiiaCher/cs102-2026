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
        if randomize:
            grid = []
            for _ in range(self.rows):
                row = [random.randint(0, 1) for _ in range(self.cols)]
                grid.append(row)
        else:
            grid = [[0 for _ in range(self.cols)] for _ in range(self.rows)]
        return grid

    def get_neighbours(self, cell: Cell) -> Cells:
        i, j = cell
        found_neighbours = []

        for i_shift in range(-1, 2):
            for j_shift in range(-1, 2):
                if i_shift == 0 and j_shift == 0:
                    continue
                new_i = i + i_shift
                new_j = j + j_shift

                if 0 <= new_i < self.rows and 0 <= new_j < self.cols:
                    found_neighbours.append(self.curr_generation[new_i][new_j])
        return found_neighbours

    def get_next_generation(self) -> Grid:
        new_grid = self.create_grid()

        for i in range(self.rows):
            for j in range(self.cols):
                current = self.curr_generation[i][j]
                alive_neighbours = self.get_neighbours((i, j)).count(1)

                if current == 1 and alive_neighbours in (2, 3):
                    new_grid[i][j] = 1

                elif current == 0 and alive_neighbours == 3:
                    new_grid[i][j] = 1

        return new_grid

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
        if self.max_generations is None:
            return False

        return self.generations >= self.max_generations

    @property
    def is_changing(self) -> bool:
        """
        Изменилось ли состояние клеток с предыдущего шага.
        """
        return self.prev_generation != self.curr_generation

    @staticmethod
    def from_file(filename: pathlib.Path) -> "GameOfLife":
        """
        Прочитать состояние клеток из указанного файла.
        """
        with open(filename, "r", encoding="utf-8") as f:
            grid_parts = f.readlines()
            grid = []

            for line in grid_parts:
                line = line.strip()
                if not line:
                    continue

                row = [int(cell) for cell in line]
                grid.append(row)
        rows = len(grid)
        cols = len(grid[0])
        life = GameOfLife((rows, cols), randomize=False)
        life.curr_generation = grid

        return life

    def save(self, filename: pathlib.Path) -> None:
        """
        Сохранить текущее состояние клеток в указанный файл.
        """
        with open(filename, "w", encoding="utf-8") as f:
            for row in self.curr_generation:
                gen_part = "".join(map(str, row))
                f.write(gen_part + "\n")
