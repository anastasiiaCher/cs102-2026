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
        if self.rows <= 0 or self.cols <= 0:
            raise ValueError("Размеры поля должны быть положительными")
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
        """Создаёт независимые строки поля из нулей или случайных 0 и 1."""
        return [[random.randint(0, 1) if randomize else 0 for _ in range(self.cols)] for _ in range(self.rows)]

    def get_neighbours(self, cell: Cell) -> Cells:
        # Copy from previous assignment
        """Возвращает состояния соседей в пределах поля, не включая саму клетку."""
        row, col = cell
        return [
            self.curr_generation[r][c]
            for r in range(max(0, row - 1), min(self.rows, row + 2))
            for c in range(max(0, col - 1), min(self.cols, col + 2))
            if (r, c) != cell
        ]

    def get_next_generation(self) -> Grid:
        # Copy from previous assignment
        """Считает новое поле по старому, не изменяя текущего поколения."""
        next_generation = self.create_grid()
        for row in range(self.rows):
            for col in range(self.cols):
                neighbours = sum(self.get_neighbours((row, col)))
                alive = self.curr_generation[row][col]
                next_generation[row][col] = int(neighbours == 3 or (alive == 1 and neighbours == 2))
        return next_generation

    def step(self) -> None:
        """
        Выполнить один шаг игры.
        """
        next_generation = self.get_next_generation()
        self.prev_generation = [row[:] for row in self.curr_generation]
        self.curr_generation = next_generation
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
        with pathlib.Path(filename).open(encoding="utf-8") as file:
            lines = [line.strip() for line in file if line.strip()]
        if not lines or not lines[0]:
            raise ValueError("Файл поля пуст")
        if any(len(line) != len(lines[0]) or any(char not in "01" for char in line) for line in lines):
            raise ValueError("Поле должно быть прямоугольным и содержать только 0 и 1")
        life = GameOfLife((len(lines), len(lines[0])), randomize=False)
        life.curr_generation = [[int(char) for char in line] for line in lines]
        return life

    def save(self, filename: pathlib.Path) -> None:
        """
        Сохранить текущее состояние клеток в указанный файл.
        """
        with pathlib.Path(filename).open("w", encoding="utf-8") as file:
            for row in self.curr_generation:
                file.write("".join(str(value) for value in row) + "\n")
