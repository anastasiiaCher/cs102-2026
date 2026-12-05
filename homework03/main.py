import abc
import copy
import curses
import pathlib
import random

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

    def get_neighbours(self, cell: tuple[int, int]) -> list[tuple[int, int]]:
        row, col = cell
        neighbours = []

        for i in range(-1, 2):
            for j in range(-1, 2):
                if i == 0 and j == 0:
                    continue

                new_row = row + i
                new_col = col + j

                if 0 <= new_row < self.rows:
                    if 0 <= new_col < self.cols:
                        neighbours.append((new_row, new_col))

        return neighbours

    def get_next_generation(self) -> list[list[int]]:
        new_grid = []

        for row in range(self.rows):
            new_line = []

            for col in range(self.cols):
                neighbours = self.get_neighbours((row, col))

                alive = sum(self.curr_generation[r][c] for r, c in neighbours)

                if self.curr_generation[row][col] == 1:
                    new_line.append(1 if alive in (2, 3) else 0)
                else:
                    new_line.append(1 if alive == 3 else 0)

            new_grid.append(new_line)

        return new_grid

    def step(self) -> None:
        self.prev_generation = copy.deepcopy(self.curr_generation)
        self.curr_generation = self.get_next_generation()
        self.generations += 1

    @property
    def is_max_generations_exceeded(self) -> bool:
        if self.max_generations is None:
            return False

        return self.generations >= self.max_generations

    @property
    def is_changing(self) -> bool:
        return self.prev_generation != self.curr_generation

    @staticmethod
    def from_file(filename: pathlib.Path) -> "GameOfLife":
        with open(filename, "r", encoding="utf-8") as file:
            lines = [line.strip() for line in file if line.strip()]

        if not lines:
            raise ValueError("Файл пуст")

        if any(set(line) - {"0", "1"} for line in lines):
            raise ValueError("Файл должен содержать только символы 0 и 1")

        if any(len(line) != len(lines[0]) for line in lines):
            raise ValueError("Все строки файла должны иметь одинаковую длину")

        life = GameOfLife((len(lines), len(lines[0])), randomize=False)

        life.curr_generation = [[int(cell) for cell in line] for line in lines]

        return life

    def save(self, filename: pathlib.Path) -> None:
        with open(filename, "w", encoding="utf-8") as file:
            for row in self.curr_generation:
                file.write("".join(map(str, row)) + "\n")


class UI(abc.ABC):
    def __init__(self, life: GameOfLife) -> None:
        self.life = life

    @abc.abstractmethod
    def run(self) -> None:
        pass


class Console(UI):
    def __init__(self, life: GameOfLife) -> None:
        super().__init__(life)

    def draw_borders(self, screen) -> None:
        screen.border()

        try:
            screen.addstr(0, 2, " Game of Life ")
        except curses.error:
            pass

    def draw_grid(self, screen) -> None:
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
        for x in range(0, self.width, self.cell_size):
            pygame.draw.line(
                self.screen, pygame.Color("black"), (x, 0), (x, self.height)
            )

        for y in range(0, self.height, self.cell_size):
            pygame.draw.line(
                self.screen, pygame.Color("black"), (0, y), (self.width, y)
            )

    def draw_grid(self) -> None:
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


if __name__ == "__main__":
    print("Игра Жизнь")
    print("Выберите интерфейс:")
    print("1 - Консольный")
    print("2 - Графический")

    choice = input("Ваш выбор: ")

    print("\nВыберите начальное состояние:")
    print("1 - Случайная генерация")
    print("2 - Загрузка из файла")

    start_choice = input("Ваш выбор: ")

    try:
        if start_choice == "2":
            filename = input("Введите путь к файлу: ")
            life = GameOfLife.from_file(pathlib.Path(filename))
            life.max_generations = 100
        else:
            life = GameOfLife((24, 80), randomize=True, max_generations=100)

        if choice == "1":
            ui = Console(life)
            ui.run()

        elif choice == "2":
            ui = GUI(life, cell_size=15, speed=10)
            ui.run()

        else:
            print("Неверный выбор интерфейса.")

    except (ValueError, FileNotFoundError) as error:
        print(f"Ошибка: {error}")
