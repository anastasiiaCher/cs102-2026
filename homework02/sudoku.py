import pathlib
import random
import typing as tp

T = tp.TypeVar("T")
DIGITS = frozenset("123456789")


def read_sudoku(path: tp.Union[str, pathlib.Path]) -> tp.List[tp.List[str]]:
    """Прочитать Судоку из указанного файла"""
    path = pathlib.Path(path)
    with path.open() as f:
        puzzle = f.read()
    return create_grid(puzzle)


def create_grid(puzzle: str) -> tp.List[tp.List[str]]:
    digits = [symbol for symbol in puzzle if symbol in DIGITS or symbol == "."]
    return group(digits, 9)


def display(grid: tp.List[tp.List[str]]) -> None:
    """Вывод Судоку"""
    width = 2
    line = "+".join(["-" * (width * 3)] * 3)
    for row in range(9):
        print("".join(grid[row][col].center(width) + ("|" if str(col) in "25" else "") for col in range(9)))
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
    if n <= 0:
        raise ValueError("Размер группы должен быть положительным")
    return [values[start : start + n] for start in range(0, len(values), n)]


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
    return grid[row]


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
    return [row[col] for row in grid]


def get_block(grid: tp.List[tp.List[str]], pos: tp.Tuple[int, int]) -> tp.List[str]:
    """Возвращает все значения из квадрата, в который попадает позиция pos
    >>> grid = read_sudoku(pathlib.Path(__file__).with_name('puzzle1.txt'))
    >>> get_block(grid, (0, 1))
    ['5', '3', '.', '6', '.', '.', '.', '9', '8']
    >>> get_block(grid, (4, 7))
    ['.', '.', '3', '.', '.', '1', '.', '.', '6']
    >>> get_block(grid, (8, 8))
    ['2', '8', '.', '.', '.', '5', '.', '7', '9']
    """
    row, col = pos
    first_row = row // 3 * 3
    first_col = col // 3 * 3
    return [grid[r][c] for r in range(first_row, first_row + 3) for c in range(first_col, first_col + 3)]


def find_empty_positions(grid: tp.List[tp.List[str]]) -> tp.Optional[tp.Tuple[int, int]]:
    """Найти первую свободную позицию в пазле
    >>> find_empty_positions([['1', '2', '.'], ['4', '5', '6'], ['7', '8', '9']])
    (0, 2)
    >>> find_empty_positions([['1', '2', '3'], ['4', '.', '6'], ['7', '8', '9']])
    (1, 1)
    >>> find_empty_positions([['1', '2', '3'], ['4', '5', '6'], ['.', '8', '9']])
    (2, 0)
    """
    for row_index, row in enumerate(grid):
        for col_index, value in enumerate(row):
            if value == ".":
                return row_index, col_index
    return None


def find_possible_values(grid: tp.List[tp.List[str]], pos: tp.Tuple[int, int]) -> tp.Set[str]:
    """Вернуть множество возможных значения для указанной позиции
    >>> grid = read_sudoku(pathlib.Path(__file__).with_name('puzzle1.txt'))
    >>> values = find_possible_values(grid, (0,2))
    >>> values == {'1', '2', '4'}
    True
    >>> values = find_possible_values(grid, (4,7))
    >>> values == {'2', '5', '9'}
    True
    """
    used = set(get_row(grid, pos)) | set(get_col(grid, pos)) | set(get_block(grid, pos))
    return set(DIGITS - used)


def solve(grid: tp.List[tp.List[str]]) -> tp.Optional[tp.List[tp.List[str]]]:
    """Решить пазл методом перебора с возвратом.
        1. Найти свободную позицию
        2. Найти все возможные значения, которые могут находиться на этой позиции
        3. Для каждого возможного значения:
            3.1. Поместить это значение на эту позицию
            3.2. Продолжить решать оставшуюся часть пазла
    >>> grid = read_sudoku(pathlib.Path(__file__).with_name('puzzle1.txt'))
    >>> solve(grid)
    [['5', '3', '4', '6', '7', '8', '9', '1', '2'], ['6', '7', '2', '1', '9', '5', '3', '4', '8'], ['1', '9', '8', '3', '4', '2', '5', '6', '7'], ['8', '5', '9', '7', '6', '1', '4', '2', '3'], ['4', '2', '6', '8', '5', '3', '7', '9', '1'], ['7', '1', '3', '9', '2', '4', '8', '5', '6'], ['9', '6', '1', '5', '3', '7', '2', '8', '4'], ['2', '8', '7', '4', '1', '9', '6', '3', '5'], ['3', '4', '5', '2', '8', '6', '1', '7', '9']]
    """
    if not _is_valid_grid(grid):
        return None

    for unit in _units(grid):
        filled = [value for value in unit if value != "."]
        if len(set(filled)) != len(filled):
            return None

    board = [row.copy() for row in grid]

    def search() -> bool:
        best_position = None
        best_values: tp.Set[str] = set()

        for row, values in enumerate(board):
            for col, value in enumerate(values):
                if value != ".":
                    continue
                candidates = find_possible_values(board, (row, col))
                if not candidates:
                    return False
                if best_position is None or len(candidates) < len(best_values):
                    best_position = row, col
                    best_values = candidates

        if best_position is None:
            return True

        row, col = best_position
        for candidate in sorted(best_values):
            board[row][col] = candidate
            if search():
                return True
        board[row][col] = "."
        return False

    return board if search() else None


def _is_valid_grid(grid: tp.List[tp.List[str]]) -> bool:
    return len(grid) == 9 and all(
        len(row) == 9 and all(value in DIGITS or value == "." for value in row) for row in grid
    )


def _units(grid: tp.List[tp.List[str]]) -> tp.Iterator[tp.List[str]]:
    yield from grid
    for col in range(9):
        yield get_col(grid, (0, col))
    for row in range(0, 9, 3):
        for col in range(0, 9, 3):
            yield get_block(grid, (row, col))


def check_solution(solution: tp.List[tp.List[str]]) -> bool:
    """Если решение solution верно, то вернуть True, в противном случае False"""
    return _is_valid_grid(solution) and all(set(unit) == DIGITS for unit in _units(solution))


def generate_sudoku(N: int) -> tp.List[tp.List[str]]:
    """Генерация судоку заполненного на N элементов
    >>> grid = generate_sudoku(40)
    >>> sum(1 for row in grid for e in row if e == '.')
    41
    >>> solution = solve(grid)
    >>> solution is not None and check_solution(solution)
    True
    >>> grid = generate_sudoku(1000)
    >>> sum(1 for row in grid for e in row if e == '.')
    0
    >>> solution = solve(grid)
    >>> solution is not None and check_solution(solution)
    True
    >>> grid = generate_sudoku(0)
    >>> sum(1 for row in grid for e in row if e == '.')
    81
    >>> solution = solve(grid)
    >>> solution is not None and check_solution(solution)
    True
    """
    # Сдвиг строки сохраняет все цифры в каждой строке, столбце и блоке.
    digits = random.sample(sorted(DIGITS), 9)
    grid = [[digits[(row * 3 + row // 3 + col) % 9] for col in range(9)] for row in range(9)]

    filled_count = max(0, min(81, N))
    for index in random.sample(range(81), 81 - filled_count):
        row, col = divmod(index, 9)
        grid[row][col] = "."
    return grid


if __name__ == "__main__":
    for fname in ["puzzle1.txt", "puzzle2.txt", "puzzle3.txt"]:
        grid = read_sudoku(pathlib.Path(__file__).with_name(fname))
        display(grid)
        solution = solve(grid)
        if solution is None:
            print(f"Puzzle {fname} can't be solved")
        else:
            display(solution)
            print("Solution is correct" if check_solution(solution) else "Ooops")
