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
        grid = []
        for _ in range(self.rows):
            row = [random.randint(0, 1) if randomize else 0 for _ in range(self.cols)]
            grid.append(row)
        return grid

    def get_neighbours(self, cell: Cell) -> Cells:
        row, col = cell
        neighbours = []
        for i in range(row - 1, row + 2):
            for j in range(col - 1, col + 2):
                if 0 <= i < self.rows and 0 <= j < self.cols and (i, j) != cell:
                    neighbours.append(self.curr_generation[i][j])
        return neighbours

    def get_next_generation(self) -> Grid:
        # Старое поле не меняем, пока не посчитаем все клетки.
        new_grid = self.create_grid()
        for row in range(self.rows):
            for col in range(self.cols):
                count = sum(self.get_neighbours((row, col)))
                if count == 3 or (count == 2 and self.curr_generation[row][col] == 1):
                    new_grid[row][col] = 1
        return new_grid

    def step(self) -> None:
        """
        Выполнить один шаг игры.
        """
        if self.is_max_generations_exceeded:
            return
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
        lines = pathlib.Path(filename).read_text(encoding="utf-8-sig").strip().splitlines()
        if not lines or any(len(line) != len(lines[0]) or set(line) - set("01") for line in lines):
            raise ValueError("Ожидается прямоугольное поле из нулей и единиц")
        life = GameOfLife((len(lines), len(lines[0])), randomize=False)
        life.curr_generation = [[int(char) for char in line] for line in lines]
        return life

    def save(self, filename: pathlib.Path) -> None:
        """
        Сохранить текущее состояние клеток в указанный файл.
        """
        with pathlib.Path(filename).open("w", encoding="utf-8") as file:
            for row in self.curr_generation:
                file.write("".join(map(str, row)) + "\n")
