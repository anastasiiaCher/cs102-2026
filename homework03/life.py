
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
        """Создать список клеток."""
        grid = []

        for _ in range(self.rows):
            row = []
            for _ in range(self.cols):
                if randomize:
                    row.append(random.randint(0, 1))
                else:
                    row.append(0)
            grid.append(row)

        return grid

    def get_neighbours(self, cell: Cell) -> Cells:
        """Вернуть список соседних клеток."""
        row, col = cell
        neighbours = []

        for i in range(row - 1, row + 2):
            for j in range(col - 1, col + 2):
                if (i, j) == cell:
                    continue

                if 0 <= i < self.rows and 0 <= j < self.cols:
                    neighbours.append(self.curr_generation[i][j])

        return neighbours

    def get_next_generation(self) -> Grid:
        """Получить следующее поколение клеток."""
        next_generation = []

        for row in range(self.rows):
            new_row = []

            for col in range(self.cols):
                neighbours = self.get_neighbours((row, col))
                alive = sum(neighbours)
                current = self.curr_generation[row][col]

                if current == 1:
                    if alive == 2 or alive == 3:
                        new_row.append(1)
                    else:
                        new_row.append(0)
                else:
                    if alive == 3:
                        new_row.append(1)
                    else:
                        new_row.append(0)

            next_generation.append(new_row)

        return next_generation

    def step(self) -> None:
        """Выполнить один шаг игры."""
        self.prev_generation = [
            row[:] for row in self.curr_generation
        ]

        self.curr_generation = self.get_next_generation()
        self.generations += 1

    @property
    def is_max_generations_exceeded(self) -> bool:
        """Проверить, достигнуто ли максимальное число поколений."""
        return (
            self.max_generations is not None
            and self.generations >= self.max_generations
        )

    @property
    def is_changing(self) -> bool:
        """Проверить, изменилось ли состояние клеток."""
        return self.prev_generation != self.curr_generation

    @staticmethod
    def from_file(filename: pathlib.Path) -> "GameOfLife":
        """Прочитать состояние клеток из файла."""
        with pathlib.Path(filename).open("r", encoding="utf-8") as file:
            grid = [
                [int(cell) for cell in line.strip()]
                for line in file
                if line.strip()
            ]

        if not grid or not grid[0]:
            raise ValueError("Файл не содержит игрового поля")

        if any(len(row) != len(grid[0]) for row in grid):
            raise ValueError("Строки игрового поля имеют разную длину")

        game = GameOfLife(
            (len(grid), len(grid[0])),
            randomize=False
        )

        game.curr_generation = grid
        return game

    def save(self, filename: pathlib.Path) -> None:
        """Сохранить текущее состояние клеток в файл."""
        with pathlib.Path(filename).open("w", encoding="utf-8") as file:
            for row in self.curr_generation:
                file.write("".join(map(str, row)) + "\n")
