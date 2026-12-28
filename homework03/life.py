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
        max_generations: tp.Optional[float] = None,
    ) -> None:
        self.rows, self.cols = size  # Размер клеточного поля
        if self.rows <= 0 or self.cols <= 0:
            raise ValueError("Размеры поля должны быть положительными")
        self.prev_generation = self.create_grid()  # Предыдущее поколение клеток
        self.curr_generation = self.create_grid(randomize)  # Текущее поколение клеток
        self.max_generations = max_generations  # Максимальное число поколений
        self.generations = 1  # Текущее число поколений

    def create_grid(self, randomize: bool = False) -> Grid:
        """Создать пустое поле или заполнить его случайными нулями и единицами."""
        if randomize:
            return [[random.randint(0, 1) for _ in range(self.cols)] for _ in range(self.rows)]
        return [[0] * self.cols for _ in range(self.rows)]

    def get_neighbours(self, cell: Cell) -> Cells:
        """Собрать значения соседей в пределах поля, пропуская саму клетку."""
        row, col = cell
        neighbours = []
        for i in range(max(0, row - 1), min(self.rows, row + 2)):
            for j in range(max(0, col - 1), min(self.cols, col + 2)):
                if (i, j) != cell:
                    neighbours.append(self.curr_generation[i][j])
        return neighbours

    def get_next_generation(self) -> Grid:
        """Вычислить все клетки по одному и тому же исходному полю."""
        result = self.create_grid()
        for row, cells in enumerate(self.curr_generation):
            for col, alive in enumerate(cells):
                count = sum(self.get_neighbours((row, col)))
                if count == 3 or (alive == 1 and count == 2):
                    result[row][col] = 1
        return result

    def step(self) -> None:
        """Перейти на одно поколение вперёд"""
        if self.is_max_generations_exceeded:
            return
        next_grid = self.get_next_generation()
        self.prev_generation = self.curr_generation
        self.curr_generation = next_grid
        self.generations += 1

    @property
    def is_max_generations_exceeded(self) -> bool:
        """Не превысило ли текущее число поколений максимально допустимое."""
        return self.max_generations is not None and self.generations >= self.max_generations

    @property
    def is_changing(self) -> bool:
        """Изменилось ли состояние клеток с предыдущего шага."""
        return self.curr_generation != self.prev_generation

    @staticmethod
    def from_file(filename: tp.Union[str, pathlib.Path]) -> "GameOfLife":
        """Прочитать состояние клеток из указанного файла."""
        lines = pathlib.Path(filename).read_text(encoding="utf-8").strip().splitlines()

        if not lines:
            raise ValueError("Файл с игровым полем пуст")

        width = len(lines[0])
        for line in lines:
            if len(line) != width:
                raise ValueError("Строки поля должны быть одинаковой длины")
            if any(char not in "01" for char in line):
                raise ValueError("В поле допустимы только 0 и 1")

        game = GameOfLife((len(lines), width), randomize=False)
        game.curr_generation = [[int(char) for char in line] for line in lines]
        return game

    def save(self, filename: tp.Union[str, pathlib.Path]) -> None:
        """Сохранить текущее состояние клеток в указанный файл."""
        lines = ["".join(map(str, row)) for row in self.curr_generation]
        pathlib.Path(filename).write_text("\n".join(lines) + "\n", encoding="utf-8")
