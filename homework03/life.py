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

    # Создание игрового поля
    def create_grid(self, randomize: bool = False) -> Grid:
        grid = []

        for row in range(self.rows):
            line = []

            for col in range(self.cols):
                if randomize:
                    line.append(random.randint(0, 1))
                else:
                    line.append(0)

            grid.append(line)

        return grid

    # Поиск соседних клеток
    def get_neighbours(self, cell: Cell) -> Cells:
        row, col = cell
        neighbours = []

        for r in range(row - 1, row + 2):
            for c in range(col - 1, col + 2):
                if (r, c) == (row, col):
                    continue

                if 0 <= r < self.rows and 0 <= c < self.cols:
                    neighbours.append(self.curr_generation[r][c])

        return neighbours

    # Рассчет следующего поколения
    def get_next_generation(self) -> Grid:
        next_generation = self.create_grid()

        for row in range(self.rows):
            for col in range(self.cols):
                cell = (row, col)
                alive_neighbours = sum(self.get_neighbours(cell))

                if self.curr_generation[row][col] == 1:
                    if alive_neighbours in (2, 3):
                        next_generation[row][col] = 1
                else:
                    if alive_neighbours == 3:
                        next_generation[row][col] = 1

        return next_generation

    # Выполнение одного шага игры
    def step(
        self,
    ) -> None:  # сохранение прошлого поколения, вычисление нового, подсчет ходов
        """
        Выполнить один шаг игры.
        """
        self.prev_generation = (
            self.curr_generation
        )  # сохранение текущего поколения как предыдущее
        self.curr_generation = self.get_next_generation()  # установка нового поколения
        self.generations += 1  # увеличение счетчика поколений на 1

    # Проверка лимита поколений
    @property
    def is_max_generations_exceeded(self) -> bool:
        """
        Не превысило ли текущее число поколений максимально допустимое.
        """
        if self.max_generations is None:
            return False

        return (
            self.generations >= self.max_generations
        )  # проверка достижения макс. количества поколений

    # Проверка поля на изменение
    @property
    def is_changing(self) -> bool:
        """
        Изменилось ли состояние клеток с предыдущего шага.
        """
        return self.curr_generation != self.prev_generation

    # Загрузка поля из файла
    @staticmethod
    def from_file(filename: pathlib.Path) -> "GameOfLife":
        """
        Прочитать состояние клеток из указанного файла.
        """
        with filename.open("r") as file:
            grid = [  # создание матрицы, генератор списка
                [int(cell) for cell in line.strip()] for line in file
            ]
        #  определение размеров поля
        rows = len(grid)
        cols = len(grid[0])

        life = GameOfLife((rows, cols), randomize=False)
        life.curr_generation = grid

        return life

    # Сохранение поля
    def save(self, filename: pathlib.Path) -> None:
        """
        Сохранить текущее состояние клеток в указанный файл.
        """
        with filename.open("w") as file:
            for row in self.curr_generation:
                line = "".join(str(cell) for cell in row)
                file.write(line + "\n")
