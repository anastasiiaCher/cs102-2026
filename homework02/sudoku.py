import pathlib
import random
import typing as tp

T = tp.TypeVar("T")


def read_sudoku(path: tp.Union[str, pathlib.Path]) -> tp.List[tp.List[str]]:
    """Прочитать Судоку из указанного файла"""
    path = pathlib.Path(path)
    with path.open() as f:
        puzzle = f.read()
    return create_grid(puzzle)


def create_grid(puzzle: str) -> tp.List[tp.List[str]]:
    digits = [c for c in puzzle if c in "123456789."]
    grid = group(digits, 9)
    return grid


def display(grid: tp.List[tp.List[str]]) -> None:
    """Вывод Судоку"""
    width = 2
    line = "+".join(["-" * (width * 3)] * 3)
    for row in range(9):
        print(
            "".join(
                grid[row][col].center(width) + ("|" if str(col) in "25" else "")
                for col in range(9)
            )
        )
        if str(row) in "25":
            print(line)
    print()


def group(values: tp.List[T], n: int) -> tp.List[tp.List[T]]:
    """
    Сгруппировать значения values в список, состоящий из списков по n элементов

    >>> group([1,2,3,4], 2)
    [[1, 2], [3, 4]]
    >>> group([1,2,3,4,5,6,7,8,9], 3)
    [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    """
    # Разбиваем одномерный список на списки длиной n с шагом n
    return [values[i : i + n] for i in range(0, len(values), n)]


def get_row(grid: tp.List[tp.List[str]], pos: tp.Tuple[int, int]) -> tp.List[str]:
    """Возвращает все значения для номера строки, указанной в pos

    >>> get_row([['1', '2', '.'], ['4', '5', '6'], ['7', '8', '9']], (0, 0))
    ['1', '2', '.']
    >>> get_row([['1', '2', '3'], ['4', '.', '6'], ['7', '8', '9']], (1, 0))
    ['4', '.', '6']
    >>> get_row([['1', '2', '3'], ['4', '5', '6'], ['.', '8', '9']], (2, 0))
    ['.', '8', '9']
    """
    row, _ = pos
    # Возвращаем список значений нужной строки
    return list(grid[row])


def get_col(grid: tp.List[tp.List[str]], pos: tp.Tuple[int, int]) -> tp.List[str]:
    """Возвращает все значения для номера столбца, указанного в pos

    >>> get_col([['1', '2', '.'], ['4', '5', '6'], ['7', '8', '9']], (0, 0))
    ['1', '4', '7']
    >>> get_col([['1', '2', '3'], ['4', '.', '6'], ['7', '8', '9']], (0, 1))
    ['2', '.', '8']
    >>> get_col([['1', '2', '3'], ['4', '5', '6'], ['.', '8', '9']], (0, 2))
    ['3', '6', '9']
    """
    _, col = pos
    # Берём элемент с индексом col из каждой строки
    return [row_values[col] for row_values in grid]


def get_block(grid: tp.List[tp.List[str]], pos: tp.Tuple[int, int]) -> tp.List[str]:
    """Возвращает все значения из квадрата, в который попадает позиция pos

    >>> grid = read_sudoku('puzzle1.txt')
    >>> get_block(grid, (0, 1))
    ['5', '3', '.', '6', '.', '.', '.', '9', '8']
    >>> get_block(grid, (4, 7))
    ['.', '.', '3', '.', '.', '1', '.', '.', '6']
    >>> get_block(grid, (8, 8))
    ['2', '8', '.', '.', '.', '5', '.', '7', '9']
    """
    row, col = pos
    # Находим координаты левого верхнего угла блока 3x3 (0, 3 или 6)
    block_row = (row // 3) * 3
    block_col = (col // 3) * 3
    return [
        grid[r][c]
        for r in range(block_row, block_row + 3)
        for c in range(block_col, block_col + 3)
    ]


def find_empty_positions(
    grid: tp.List[tp.List[str]],
) -> tp.Optional[tp.Tuple[int, int]]:
    """Найти первую свободную позицию в пазле

    >>> find_empty_positions([['1', '2', '.'], ['4', '5', '6'], ['7', '8', '9']])
    (0, 2)
    >>> find_empty_positions([['1', '2', '3'], ['4', '.', '6'], ['7', '8', '9']])
    (1, 1)
    >>> find_empty_positions([['1', '2', '3'], ['4', '5', '6'], ['.', '8', '9']])
    (2, 0)
    """
    for row in range(len(grid)):
        for col in range(len(grid[row])):
            if grid[row][col] == ".":
                return (row, col)
    # Свободных клеток ('.') не осталось
    return None


def find_possible_values(
    grid: tp.List[tp.List[str]], pos: tp.Tuple[int, int]
) -> tp.Set[str]:
    """Вернуть множество возможных значения для указанной позиции

    >>> grid = read_sudoku('puzzle1.txt')
    >>> values = find_possible_values(grid, (0,2))
    >>> values == {'1', '2', '4'}
    True
    >>> values = find_possible_values(grid, (4,7))
    >>> values == {'2', '5', '9'}
    True
    """
    all_values = set("123456789")
    used_values = (
        set(get_row(grid, pos)) | set(get_col(grid, pos)) | set(get_block(grid, pos))
    )
    # Исключаем цифры, уже занятые в строке, столбце или квадрате 3x3
    return all_values - used_values


def _solve_backtracking(
    grid: tp.List[tp.List[str]], randomize: bool = False
) -> tp.Optional[tp.List[tp.List[str]]]:
    """Вспомогательный решатель методом поиска с возвратом (backtracking)"""
    empty_pos = find_empty_positions(grid)
    # Базовый случай 1: пустых клеток нет — пазл решён
    if empty_pos is None:
        return grid

    row, col = empty_pos
    candidates = list(find_possible_values(grid, empty_pos))
    if randomize:
        random.shuffle(candidates)

    for value in candidates:
        # 3.1. Подставляем кандидат в клетку
        grid[row][col] = value
        # 3.2. Решаем оставшуюся часть поля рекурсивно
        if _solve_backtracking(grid, randomize=randomize) is not None:
            return grid
        # Откат при тупике
        grid[row][col] = "."

    # Базовый случай 2: ни один кандидат не подходит
    return None


def solve(grid: tp.List[tp.List[str]]) -> tp.Optional[tp.List[tp.List[str]]]:
    """Решение пазла, заданного в grid

    Как решать Судоку?
        1. Найти свободную позицию
        2. Найти все возможные значения, которые могут находиться на этой позиции
        3. Для каждого возможного значения:
            3.1. Поместить это значение на эту позицию
            3.2. Продолжить решать оставшуюся часть пазла

    >>> grid = read_sudoku('puzzle1.txt')
    >>> solve(grid)
    [['5', '3', '4', '6', '7', '8', '9', '1', '2'], ['6', '7', '2', '1', '9', '5', '3', '4', '8'], ['1', '9', '8', '3', '4', '2', '5', '6', '7'], ['8', '5', '9', '7', '6', '1', '4', '2', '3'], ['4', '2', '6', '8', '5', '3', '7', '9', '1'], ['7', '1', '3', '9', '2', '4', '8', '5', '6'], ['9', '6', '1', '5', '3', '7', '2', '8', '4'], ['2', '8', '7', '4', '1', '9', '6', '3', '5'], ['3', '4', '5', '2', '8', '6', '1', '7', '9']]
    """
    return _solve_backtracking(grid, randomize=False)


def check_solution(solution: tp.List[tp.List[str]]) -> bool:
    """Если решение solution верно, то вернуть True, в противном случае False"""
    if not solution or len(solution) != 9:
        return False

    expected = set("123456789")

    # Проверяем каждую строку и каждый столбец на наличие всех цифр 1..9 без повторов
    for idx in range(9):
        row_vals = get_row(solution, (idx, 0))
        col_vals = get_col(solution, (0, idx))
        if len(row_vals) != 9 or set(row_vals) != expected:
            return False
        if len(col_vals) != 9 or set(col_vals) != expected:
            return False

    # Проверяем все 9 блоков 3x3
    for block_r in range(0, 9, 3):
        for block_c in range(0, 9, 3):
            block_vals = get_block(solution, (block_r, block_c))
            if len(block_vals) != 9 or set(block_vals) != expected:
                return False

    return True


def generate_sudoku(N: int) -> tp.List[tp.List[str]]:
    """Генерация судоку заполненного на N элементов
    >>> grid = generate_sudoku(40)
    >>> sum(1 for row in grid for e in row if e == '.')
    41
    >>> solution = solve(grid)
    >>> check_solution(solution)
    True
    >>> grid = generate_sudoku(1000)
    >>> sum(1 for row in grid for e in row if e == '.')
    0
    >>> solution = solve(grid)
    >>> check_solution(solution)
    True
    >>> grid = generate_sudoku(0)
    >>> sum(1 for row in grid for e in row if e == '.')
    81
    >>> solution = solve(grid)
    >>> check_solution(solution)
    True
    """
    # Генерируем случайное полностью заполненное корректное поле
    empty_grid = [["." for _ in range(9)] for _ in range(9)]
    solved = _solve_backtracking(empty_grid, randomize=True)
    if solved is None:
        solved = empty_grid

    total_cells = 81
    if N >= total_cells:
        return solved
    if N <= 0:
        return [["." for _ in range(9)] for _ in range(9)]

    # Удаляем (81 - N) случайных подсказок, оставляя ровно N заполненных клеток
    cells_to_remove = total_cells - N
    all_positions = [(r, c) for r in range(9) for c in range(9)]
    for r, c in random.sample(all_positions, cells_to_remove):
        solved[r][c] = "."

    return solved


if __name__ == "__main__":
    for fname in ["puzzle1.txt", "puzzle2.txt", "puzzle3.txt"]:
        grid = read_sudoku(fname)
        display(grid)
        solution = solve(grid)
        if not solution:
            print(f"Puzzle {fname} can't be solved")
        else:
            display(solution)
            print("Solution is correct" if check_solution(solution) else "Ooops")
