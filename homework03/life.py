import random
from pathlib import Path

Cell = tuple[int, int]
Cells = list[int]
Grid = list[Cells]


class GameOfLife:
    """Хранить состояние поля и реализовывать правила игры."""

    def __init__(
        self,
        size: tuple[int, int],
        randomize: bool = True,
        max_generations: int | None = None,
    ) -> None:
        """Инициализировать поле, счетчик и предел поколений."""
        self.rows, self.cols = size
        self.prev_generation = self.create_grid()
        self.curr_generation = self.create_grid(randomize)
        self.max_generations = max_generations
        self.generations = 1

    def create_grid(self, randomize: bool = False) -> Grid:
        """Создать случайное или пустое поле."""
        if randomize:
            columns = range(self.cols)
            rows = range(self.rows)
            return [[random.randint(0, 1) for _ in columns] for _ in rows]
        return [[0] * self.cols for _ in range(self.rows)]

    def get_neighbours(self, cell: Cell) -> Cells:
        """Вернуть состояния соседних клеток в границах поля."""
        row, col = cell
        neighbours = []
        for r in range(max(0, row - 1), min(self.rows, row + 2)):
            for c in range(max(0, col - 1), min(self.cols, col + 2)):
                if (r, c) != cell:
                    neighbours.append(self.curr_generation[r][c])
        return neighbours

    def get_next_generation(self) -> Grid:
        """Рассчитать следующее поколение клеток."""
        grid = self.create_grid()
        for row in range(self.rows):
            for col in range(self.cols):
                count = sum(self.get_neighbours((row, col)))
                alive = self.curr_generation[row][col] == 1
                if count == 3 or (count == 2 and alive):
                    grid[row][col] = 1
        return grid

    def step(self) -> None:
        """Выполнить один шаг симуляции."""
        self.prev_generation = self.curr_generation
        self.curr_generation = self.get_next_generation()
        self.generations += 1

    @property
    def is_max_generations_exceeded(self) -> bool:
        """Проверить достижение предела поколений."""
        limit = self.max_generations
        return limit is not None and self.generations >= limit

    @property
    def is_changing(self) -> bool:
        """Проверить, отличаются ли соседние поколения."""
        return self.curr_generation != self.prev_generation

    @staticmethod
    def from_file(filename: str | Path) -> "GameOfLife":
        """Загрузить игровое поле из файла."""
        lines = Path(filename).read_text(encoding="utf-8").strip().splitlines()
        width = len(lines[0]) if lines else 0
        invalid_size = any(len(line) != width for line in lines)
        invalid_cells = any(set(line) - {"0", "1"} for line in lines)
        if not lines or invalid_size or invalid_cells:
            raise ValueError(
                "В файле должно быть прямоугольное поле из нулей и единиц.",
            )
        life = GameOfLife((len(lines), len(lines[0])), randomize=False)
        life.curr_generation = [[int(cell) for cell in line] for line in lines]
        return life

    def save(self, filename: str | Path) -> None:
        """Сохранить текущее поле в файл."""
        lines = ["".join(map(str, row)) for row in self.curr_generation]
        Path(filename).write_text("\n".join(lines) + "\n", encoding="utf-8")
