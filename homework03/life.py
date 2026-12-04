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
        self.rows, self.cols = size
        self.prev_generation = self.create_grid()
        self.curr_generation = self.create_grid(randomize=randomize)
        self.max_generations = max_generations
        self.generations = 1

    def create_grid(self, randomize: bool = False) -> Grid:
        """Создать пустое или случайное поле."""
        return [[random.randint(0, 1) if randomize else 0 for _ in range(self.cols)] for _ in range(self.rows)]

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
        """Рассчитать новое поле по состоянию текущего поколения."""
        next_generation = self.create_grid()
        for row in range(self.rows):
            for col in range(self.cols):
                live_neighbours = sum(self.get_neighbours((row, col)))
                alive = self.curr_generation[row][col] == 1
                next_generation[row][col] = int(live_neighbours == 3 or (alive and live_neighbours == 2))
        return next_generation

    def step(self) -> None:
        """Выполнить один шаг игры."""
        if self.is_max_generations_exceeded:
            return
        next_generation = self.get_next_generation()
        self.prev_generation = self.curr_generation
        self.curr_generation = next_generation
        self.generations += 1

    @property
    def is_max_generations_exceeded(self) -> bool:
        """Проверить, достигнут ли заданный предел поколений."""
        return self.max_generations is not None and self.generations >= self.max_generations

    @property
    def is_changing(self) -> bool:
        """Проверить, отличается ли текущее поле от предыдущего."""
        return self.curr_generation != self.prev_generation

    @staticmethod
    def from_file(filename: tp.Union[str, pathlib.Path]) -> "GameOfLife":
        """Прочитать прямоугольное поле из строк с нулями и единицами."""
        lines = pathlib.Path(filename).read_text(encoding="utf-8").strip().splitlines()
        if not lines or any(len(line) != len(lines[0]) or set(line) - {"0", "1"} for line in lines):
            raise ValueError("Ожидается непустое прямоугольное поле из нулей и единиц")
        life = GameOfLife((len(lines), len(lines[0])), randomize=False)
        life.curr_generation = [[int(cell) for cell in line] for line in lines]
        return life

    def save(self, filename: tp.Union[str, pathlib.Path]) -> None:
        """Записать текущее поле, по одной строке клеток на строку файла."""
        lines = ["".join(str(cell) for cell in row) for row in self.curr_generation]
        pathlib.Path(filename).write_text("\n".join(lines) + "\n", encoding="utf-8")
