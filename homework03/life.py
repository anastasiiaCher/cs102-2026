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
        max_generations: tp.Optional[int] = None,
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
            """
            Создание списка клеток.
    
            Клетка считается живой, если ее значение равно 1, в противном случае клетка
            считается мертвой, то есть, ее значение равно 0.
    
            Parameters
            ----------
            randomize : bool
                Если значение истина, то создается матрица, где каждая клетка может
                быть равновероятно живой или мертвой, иначе все клетки создаются мертвыми.
    
            Returns
            ----------
            out : Grid
                Матрица клеток размером `cell_height` х `cell_width`.
            """
    # рандомизируем заданные клетки, задаем рандомно значение из 1 и 0, 
    # если параметр randomize принимает значение true 
    # иначе возвращаем пустое поле
            return [[random.randint(0, 1) if randomize else 0
                     # создаем необходимое количество строк и столбцов
                    for _ in range(self.cols)] 
                    for _ in range(self.rows)]

    def get_neighbours(self, cell: Cell) -> Cells:
            """
            Вернуть список соседних клеток для клетки `cell`.
    
            Соседними считаются клетки по горизонтали, вертикали и диагоналям,
            то есть, во всех направлениях.
    
            Parameters
            ----------
            cell : Cell
                Клетка, для которой необходимо получить список соседей. Клетка
                представлена кортежем, содержащим ее координаты на игровом поле.
    
            Returns
            ----------
            out : Cells
                Список соседних клеток.
            """
            # получаем координаты клетки и создаем пустой список,
            # куда будем заносить соседей
            row, col = cell
            neighbours = []
            # проходимся по столбцам и строкам в поисках соседей
            for i in range(row - 1, row + 2):
                for j in range(col - 1, col + 2):
                    # если мы встречаем клетку,
                    # соседей которой мы рассматриваем, 
                    # то мы ее не считаем, и продолжаем
                    if (i, j) == (row, col):
                        continue
                    # проверяем не обратились ли к клетке за пределами поля 
                    # или существует ли эта строка или столбец
                    if 0 <= i < self.rows and 0 <= j < self.cols:
                        # добавляем значение соседа в список 
                        neighbours.append(self.curr_generation[i][j])
            return neighbours
        # возвращаем готовый список из всех соседей

    def get_next_generation(self) -> Grid:
            """
            Получить следующее поколение клеток.
    
            Returns
            ----------
            out : Grid
                Новое поколение клеток.
            """
            # создаем новое игровое поле
            new_grid = self.create_grid()
            # проходимся по элементам в строках и столбцах
            for row in range(self.rows):
                for col in range(self.cols):
                    # считаем количество живых соседей
                    n = sum(self.get_neighbours((row, col)))
                    # если наша клетка живая
                    if self.curr_generation[row][col]:
                        # проверяем выживет ли клетка
                        new_grid[row][col] = int(n in (2, 3))
                    # если клетка мертвая
                    else:
                        # проверяем не родится ли новая клетка, 
                        # условие для ее рождения ровно 3 соседа
                        new_grid[row][col] = int(n == 3)
            return new_grid

    def step(self) -> None:
        """
        Выполнить один шаг игры.
        """
        # запоминаем текущее поколение, как предыдущее
        self.prev_generation = self.curr_generation
        # генерируем новое поколение
        self.curr_generation = self.get_next_generation()
        # увеличиваем счетчик поколений
        self.generations += 1

# это декоратор, чтобы можно было обращаться к методу без скобок,
# как к обычному атрибуту
    @property
    def is_max_generations_exceeded(self) -> bool:
        """
        Не превысило ли текущее число поколений максимально допустимое.
        """
        # если ограничение не задано, то возвращаем False
        if self.max_generations is None:
            return False
        # иначе сравниваем текущее количество и максимальное
        return self.generations >= self.max_generations
    
    @property
    def is_changing(self) -> bool:
        """
        Изменилось ли состояние клеток с предыдущего шага.
        """
        # проверяем изменилось ли,
        # чтобы можно было остановить игру, например,
        # когда все клетки мертвы, или установилась стабильная фигура
        return self.prev_generation != self.curr_generation

    @staticmethod
    def from_file(filename: pathlib.Path) -> "GameOfLife":
        """
        Прочитать состояние клеток из указанного файла.
        """
        # открываем файл и читаем
        with open(filename, "r") as file:
            # рассматриваем наше поле, переводим его в матрицу чисел
            grid = [
                 [int(cell) for cell in line.strip()]
                 for line in file
                 if line.strip()
                 ]
        # определяем размер поля
        rows = len(grid)
        cols = len(grid[0])
        # создаем пустое поле по размерам
        game = GameOfLife((rows, cols), randomize=False)
        # делаем текущее поле импортированным из файла
        game.curr_generation = grid
        # возвращаем готовое поле
        return game 

    def save(self, filename: pathlib.Path) -> None:
        """
        Сохранить текущее состояние клеток в указанный файл.
        """
        # открываем файлик для записи
        with open(filename, "w") as file:
            # рассматриваем строки текущего поля
            for row in self.curr_generation:
                # записываем их в файл без разделителя, 
                # переводя в строку и перенося каждую строку на новую
                file.write("".join(map(str, row)) + "\n")