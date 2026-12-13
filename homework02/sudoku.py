import pathlib
import random
import typing as tp

T = tp.TypeVar("T")


def read_sudoku(path: tp.Union[str, pathlib.Path]) -> tp.List[tp.List[str]]:
    """Прочитать Судоку из указанного файла"""
    path = pathlib.Path(path)
    with path.open(encoding="utf-8") as f:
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
        cells = []
        for col in range(9):
            cells.append(grid[row][col].center(width))
            if str(col) in "25":
                cells.append("|")
        print("".join(cells))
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
    return grid[pos[0]]


def get_col(grid: tp.List[tp.List[str]], pos: tp.Tuple[int, int]) -> tp.List[str]:
    """Возвращает все значения для номера столбца, указанного в pos
    >>> get_col([['1', '2', '.'], ['4', '5', '6'], ['7', '8', '9']], (0, 0))
    ['1', '4', '7']
    >>> get_col([['1', '2', '3'], ['4', '.', '6'], ['7', '8', '9']], (0, 1))
    ['2', '.', '8']
    >>> get_col([['1', '2', '3'], ['4', '5', '6'], ['.', '8', '9']], (0, 2))
    ['3', '6', '9']
    """
    return [grid[row][pos[1]] for row in range(len(grid))]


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
    size = int(len(grid) ** 0.5)
    first_row = pos[0] // size * size
    first_col = pos[1] // size * size
    rows = range(first_row, first_row + size)
    cols = range(first_col, first_col + size)
    return [grid[row][col] for row in rows for col in cols]


def find_empty_positions(grid: tp.List[tp.List[str]]) -> tp.Optional[tp.Tuple[int, int]]:
    """Найти первую свободную позицию в пазле
    >>> find_empty_positions([['1', '2', '.'], ['4', '5', '6'], ['7', '8', '9']])
    (0, 2)
    >>> find_empty_positions([['1', '2', '3'], ['4', '.', '6'], ['7', '8', '9']])
    (1, 1)
    >>> find_empty_positions([['1', '2', '3'], ['4', '5', '6'], ['.', '8', '9']])
    (2, 0)
    """
    for row_index, row_values in enumerate(grid):
        for col_index, value in enumerate(row_values):
            if value == ".":
                return (row_index, col_index)
    return None


def find_possible_values(grid: tp.List[tp.List[str]], pos: tp.Tuple[int, int]) -> tp.Set[str]:
    """Вернуть множество возможных значения для указанной позиции
    >>> grid = read_sudoku('puzzle1.txt')
    >>> values = find_possible_values(grid, (0,2))
    >>> values == {'1', '2', '4'}
    True
    >>> values = find_possible_values(grid, (4,7))
    >>> values == {'2', '5', '9'}
    True
    """
    used = set(get_row(grid, pos)) | set(get_col(grid, pos)) | set(get_block(grid, pos))
    return set("123456789") - used


def solve(grid: tp.List[tp.List[str]]) -> tp.Optional[tp.List[tp.List[str]]]:
    """Решение пазла, заданного в grid

    Как решать Судоку?
    1. Найти свободную позицию
    2. Найти все возможные значения, которые могут находиться на этой позиции
    3. Для каждого возможного значения:
        3.1. Поместить это значение на эту позицию
        3.2. Продолжить решать оставшуюся часть пазла

    >>> grid = read_sudoku('puzzle1.txt')
    >>> solution = solve(grid)
    >>> for row in solution:
    ...     print(row)
    ['5', '3', '4', '6', '7', '8', '9', '1', '2']
    ['6', '7', '2', '1', '9', '5', '3', '4', '8']
    ['1', '9', '8', '3', '4', '2', '5', '6', '7']
    ['8', '5', '9', '7', '6', '1', '4', '2', '3']
    ['4', '2', '6', '8', '5', '3', '7', '9', '1']
    ['7', '1', '3', '9', '2', '4', '8', '5', '6']
    ['9', '6', '1', '5', '3', '7', '2', '8', '4']
    ['2', '8', '7', '4', '1', '9', '6', '3', '5']
    ['3', '4', '5', '2', '8', '6', '1', '7', '9']
    """
    pos = find_empty_positions(grid)
    if pos is None:
        return grid

    row, col = pos
    for value in sorted(find_possible_values(grid, pos)):
        grid[row][col] = value
        solution = solve(grid)
        if solution is not None:
            return solution
        grid[row][col] = "."
    return None


def check_solution(solution: tp.List[tp.List[str]]) -> bool:
    """Если решение solution верно, то вернуть True, в противном случае False
    >>> grid = read_sudoku('puzzle1.txt')
    >>> check_solution(solve(grid))
    True
    >>> check_solution([['1'] * 9] * 9)
    False
    """
    n = len(solution)
    expected = {str(value) for value in range(1, n + 1)}
    for index in range(n):
        if set(get_row(solution, (index, 0))) != expected:
            return False
        if set(get_col(solution, (0, index))) != expected:
            return False

    size = int(n**0.5)
    for row in range(0, n, size):
        for col in range(0, n, size):
            if set(get_block(solution, (row, col))) != expected:
                return False
    return True


def generate_sudoku(N: int) -> tp.List[tp.List[str]]:  # pylint: disable=invalid-name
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
    size = 9
    filled = max(0, min(N, size * size))
    grid = []
    for row in range(size):
        values = [str((row * 3 + row // 3 + col) % size + 1) for col in range(size)]
        grid.append(values)
    positions = [(row, col) for row in range(size) for col in range(size)]
    random.shuffle(positions)
    for row, col in positions[: size * size - filled]:
        grid[row][col] = "."
    return grid


if __name__ == "__main__":
    for fname in ["puzzle1.txt", "puzzle2.txt", "puzzle3.txt"]:
        board = read_sudoku(fname)
        display(board)
        answer = solve(board)
        if not answer:
            print(f"Puzzle {fname} can't be solved")
        else:
            display(answer)
            print("Solution is correct" if check_solution(answer) else "Ooops")
