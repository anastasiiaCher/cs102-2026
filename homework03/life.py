import abc
import copy
import curses
import pathlib
import random
import typing as tp

import pygame


class GameOfLife:
    def __init__(
        self,
        size: tuple[int, int],
        randomize: bool = True,
        max_generations: int | None = None,
    ) -> None:
        self.rows, self.cols = size

        self.prev_generation = self.create_grid()
        self.curr_generation = self.create_grid(randomize=randomize)

        self.max_generations = max_generations
        self.generations = 1

    def create_grid(self, randomize: bool = False) -> list[list[int]]:
        """Создание матрицы клеток."""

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

    def get_neighbours(self, cell: tuple[int, int]) -> list[int]:
        row, col = cell
        neighbours = []

        for i in range(row - 1, row + 2):
            for j in range(col - 1, col + 2):
                if (i, j) == (row, col):
                    continue

                if 0 <= i < len(self.curr_generation):
                    if 0 <= j < len(self.curr_generation[0]):
                        neighbours.append(self.curr_generation[i][j])

        return neighbours

    def get_next_generation(self):
        """Получить следующее поколение клеток."""
        next_generation = []

        for row in range(len(self.curr_generation)):
            new_row = []

            for col in range(len(self.curr_generation[row])):
                # Получаем значения соседних клеток
                neighbours = self.get_neighbours((row, col))

                # Подсчитываем количество живых соседей
                alive = sum(neighbours)

                # Получаем текущее состояние клетки
                current_cell = self.curr_generation[row][col]

                # Применяем правила игры «Жизнь»
                if current_cell == 1:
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
        """Выполнение одного шага игры."""

        self.prev_generation = copy.deepcopy(self.curr_generation)
        self.curr_generation = self.get_next_generation()

        self.generations += 1

    @property
    def is_max_generations_exceeded(self) -> bool:
        """Проверка ограничения числа поколений."""

        if self.max_generations is None:
            return False

        return self.generations >= self.max_generations

    @property
    def is_changing(self) -> bool:
        """Проверка изменения состояния клеток."""

        return self.prev_generation != self.curr_generation

    @staticmethod
    def from_file(filename: pathlib.Path) -> "GameOfLife":
        """Загрузка состояния игры из файла."""

        with open(filename, "r", encoding="utf-8") as file:
            lines = [line.strip() for line in file if line.strip()]

        if not lines:
            raise ValueError("Файл пуст")

        if any(set(line) - {"0", "1"} for line in lines):
            raise ValueError("Файл должен содержать только 0 и 1")

        if any(len(line) != len(lines[0]) for line in lines):
            raise ValueError("Все строки должны иметь одинаковую длину")

        life = GameOfLife((len(lines), len(lines[0])), randomize=False)

        life.curr_generation = [[int(cell) for cell in line] for line in lines]

        return life

    def save(self, filename: pathlib.Path) -> None:
        """Сохранение состояния игры в файл."""

        with open(filename, "w", encoding="utf-8") as file:
            for row in self.curr_generation:
                file.write("".join(map(str, row)) + "\n")


class UI(abc.ABC):
    """Абстрактный класс интерфейса."""

    def __init__(self, life: GameOfLife) -> None:
        self.life = life

    @abc.abstractmethod
    def run(self) -> None:
        pass


class Console(UI):
    """Консольный интерфейс игры."""

    def __init__(self, life: GameOfLife) -> None:
        super().__init__(life)

    def draw_borders(self, screen) -> None:
        """Отрисовка рамки."""

        screen.border()

    def draw_grid(self, screen) -> None:
        """Отрисовка состояния клеток."""

        max_y, max_x = screen.getmaxyx()

        visible_rows = min(self.life.rows, max_y - 2)
        visible_cols = min(self.life.cols, max_x - 2)

        for row in range(visible_rows):
            for col in range(visible_cols):

                if self.life.curr_generation[row][col] == 1:
                    symbol = "O"
                else:
                    symbol = " "

                try:
                    screen.addstr(row + 1, col + 1, symbol)
                except curses.error:
                    pass

    def run(self) -> None:
        """Запуск консольной игры."""

        screen = curses.initscr()

        try:
            curses.noecho()
            curses.cbreak()

            screen.keypad(True)
            screen.timeout(100)

            running = True

            while running:
                screen.clear()

                self.draw_borders(screen)
                self.draw_grid(screen)

                try:
                    screen.addstr(
                        0, 2, f" Generation: {self.life.generations} | Q - exit "
                    )
                except curses.error:
                    pass

                screen.refresh()

                key = screen.getch()

                if key in (ord("q"), ord("Q")):
                    running = False
                    continue

                if self.life.is_changing and not self.life.is_max_generations_exceeded:
                    self.life.step()

        finally:
            curses.nocbreak()
            screen.keypad(False)
            curses.echo()
            curses.endwin()


class GUI(UI):
    """Графический интерфейс игры."""

    def __init__(self, life: GameOfLife, cell_size: int = 10, speed: int = 10) -> None:
        pygame.init()

        super().__init__(life)

        self.cell_size = cell_size
        self.speed = speed

        self.width = life.cols * cell_size
        self.height = life.rows * cell_size

        self.screen = pygame.display.set_mode((self.width, self.height))

        pygame.display.set_caption("Game of Life")

        self.clock = pygame.time.Clock()

        self.paused = False
        self.edited = False

    def draw_lines(self) -> None:
        """Отрисовка линий игрового поля."""

        for x in range(0, self.width, self.cell_size):
            pygame.draw.line(
                self.screen, pygame.Color("black"), (x, 0), (x, self.height)
            )

        for y in range(0, self.height, self.cell_size):
            pygame.draw.line(
                self.screen, pygame.Color("black"), (0, y), (self.width, y)
            )

    def draw_grid(self) -> None:
        """Отрисовка клеток игрового поля."""

        for row in range(self.life.rows):
            for col in range(self.life.cols):

                if self.life.curr_generation[row][col] == 1:
                    color = pygame.Color("green")
                else:
                    color = pygame.Color("white")

                pygame.draw.rect(
                    self.screen,
                    color,
                    (
                        col * self.cell_size,
                        row * self.cell_size,
                        self.cell_size,
                        self.cell_size,
                    ),
                )

    def handle_events(self) -> bool:
        """Обработка действий пользователя."""

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                return False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    self.paused = not self.paused

            if (
                event.type == pygame.MOUSEBUTTONDOWN
                and self.paused
                and event.button == 1
            ):
                col = event.pos[0] // self.cell_size
                row = event.pos[1] // self.cell_size

                if 0 <= row < self.life.rows:
                    if 0 <= col < self.life.cols:

                        self.life.curr_generation[row][col] = (
                            1 - self.life.curr_generation[row][col]
                        )

                        self.edited = True

        return True

    def run(self) -> None:
        """Запуск графической игры."""

        running = True

        while running:

            running = self.handle_events()

            if not running:
                break

            if not self.paused:

                if (
                    self.life.is_changing or self.edited
                ) and not self.life.is_max_generations_exceeded:

                    self.life.step()
                    self.edited = False

            self.screen.fill(pygame.Color("white"))

            self.draw_grid()
            self.draw_lines()

            pygame.display.flip()

            self.clock.tick(self.speed)

        pygame.quit()
