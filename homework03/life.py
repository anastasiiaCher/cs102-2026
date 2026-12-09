import pathlib
import random
import typing as tp

Cell = tp.Tuple[int, int]
Cells = tp.List[int]
Grid = tp.List[Cells]


# Здесь хранятся поле и правила игры. И окно, и консоль получают поколения из этого класса.
class GameOfLife:
    def __init__(
        self, size: tp.Tuple[int, int], randomize: bool = True, max_generations: tp.Optional[int] = None
    ) -> None:
        # Размер поля задаётся в клетках. Начальная расстановка считается первым поколением.
        self.rows, self.cols = size
        self.prev_generation = self.create_grid()
        self.curr_generation = self.create_grid(randomize)
        self.max_generations = max_generations
        self.generations = 1

    def create_grid(self, randomize: bool = False) -> Grid:
        # Каждая строка — отдельный список: 0 означает пустую клетку, 1 — живую.
        return [[random.randint(0, 1) if randomize else 0 for _ in range(self.cols)] for _ in range(self.rows)]

    def get_neighbours(self, cell: Cell) -> Cells:
        # Проверяем квадрат 3 × 3 вокруг клетки. На краю ограничиваем область размерами поля.
        row, col = cell
        return [
            self.curr_generation[y][x]
            for y in range(max(0, row - 1), min(self.rows, row + 2))
            for x in range(max(0, col - 1), min(self.cols, col + 2))
            # Саму клетку исключаем: в центре остаётся восемь соседей, в углу — три.
            if (y, x) != cell
        ]

    def get_next_generation(self) -> Grid:
        # Пишем в отдельное поле, чтобы все клетки обновились по одному и тому же старому поколению.
        result = self.create_grid()
        for row, cells in enumerate(self.curr_generation):
            for col, alive in enumerate(cells):
                count = sum(self.get_neighbours((row, col)))
                # При трёх соседях клетка будет живой, при двух сохранит состояние, в остальных случаях погибнет или останется пустой.
                result[row][col] = int(count == 3 or (count == 2 and alive == 1))
        return result

    def step(self) -> None:
        # Запоминаем старое поле для сравнения, устанавливаем новое и увеличиваем номер поколения.
        self.prev_generation, self.curr_generation = self.curr_generation, self.get_next_generation()
        self.generations += 1

    @property
    def is_max_generations_exceeded(self) -> bool:
        # Если задан предел, останавливаемся при его достижении.
        return self.max_generations is not None and self.generations >= self.max_generations

    @property
    def is_changing(self) -> bool:
        # Сравниваем два поля целиком. Если они совпали, расстановка больше не меняется.
        return self.curr_generation != self.prev_generation

    @staticmethod
    def from_file(filename: tp.Union[str, pathlib.Path]) -> "GameOfLife":
        # Читаем по одной строке поля, проверяем длину строк и допустимые символы, затем создаём игру.
        lines = pathlib.Path(filename).read_text(encoding="utf-8").strip().splitlines()
        if not lines or any(len(line) != len(lines[0]) or set(line) - {"0", "1"} for line in lines):
            raise ValueError("Ожидается прямоугольное поле из нулей и единиц.")
        game = GameOfLife((len(lines), len(lines[0])), randomize=False)
        game.curr_generation = [list(map(int, line)) for line in lines]
        return game

    def save(self, filename: tp.Union[str, pathlib.Path]) -> None:
        # Записываем каждую строку клеток как последовательность цифр, чтобы from_file могла восстановить поле.
        lines = ["".join(map(str, row)) for row in self.curr_generation]
        pathlib.Path(filename).write_text("\n".join(lines) + "\n", encoding="utf-8")
