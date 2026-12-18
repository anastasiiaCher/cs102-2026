"""Решатель и генератор Судоку."""

import pathlib
import random
import sys
import typing as tp

T = tp.TypeVar("T")


def group(values: tp.List[T], n: int) -> tp.List[tp.List[T]]:
    """Сгруппировать значения values в список, состоящий из списков по n элементов.

    >>> group([1, 2, 3, 4], 2)
    [[1, 2], [3, 4]]
    >>> group([1, 2, 3, 4, 5, 6, 7, 8, 9], 3)
    [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    """
    return [values[i : i + n] for i in range(0, len(values), n)]


def create_grid(puzzle: str) -> tp.List[tp.List[str]]:
    """Создать матрицу 9x9 из строки с пазлом."""
    digits = [c for c in puzzle if c in "123456789."]
    return group(digits, 9)


def read_sudoku(path: tp.Union[str, pathlib.Path]) -> tp.List[tp.List[str]]:
    """Прочитать Судоку из указанного файла."""
    path = pathlib.Path(path)
    with path.open() as f:
        puzzle = f.read()
    return create_grid(puzzle)


def get_row(grid: tp.List[tp.List[str]], pos: tp.Tuple[int, int]) -> tp.List[str]:
    """Возвращает все значения для номера строки, указанной в pos.

    >>> get_row([['1', '2', '.'], ['4', '5', '6'], ['7', '8', '9']], (0, 0))
    ['1', '2', '.']
    >>> get_row([['1', '2', '3'], ['4', '.', '6'], ['7', '8', '9']], (1, 0))
    ['4', '.', '6']
    >>> get_row([['1', '2', '3'], ['4', '5', '6'], ['.', '8', '9']], (2, 0))
    ['.', '8', '9']
    """
    row, _ = pos
    return list(grid[row])


def get_col(grid: tp.List[tp.List[str]], pos: tp.Tuple[int, int]) -> tp.List[str]:
    """Возвращает все значения для номера столбца, указанного в pos.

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
    """Возвращает все значения из квадрата, в который попадает позиция pos.

    >>> grid = read_sudoku('puzzles/puzzle1.txt')
    >>> get_block(grid, (0, 1))
    ['5', '3', '.', '6', '.', '.', '.', '9', '8']
    >>> get_block(grid, (4, 7))
    ['.', '.', '3', '.', '.', '1', '.', '.', '6']
    >>> get_block(grid, (8, 8))
    ['2', '8', '.', '.', '.', '5', '.', '7', '9']
    """
    row, col = pos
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
    """Найти первую свободную позицию в пазле.

    >>> find_empty_positions([['1', '2', '.'], ['4', '5', '6'], ['7', '8', '9']])
    (0, 2)
    >>> find_empty_positions([['1', '2', '3'], ['4', '.', '6'], ['7', '8', '9']])
    (1, 1)
    >>> find_empty_positions([['1', '2', '3'], ['4', '5', '6'], ['.', '8', '9']])
    (2, 0)
    """
    for row_idx, row in enumerate(grid):
        for col_idx, value in enumerate(row):
            if value == ".":
                return (row_idx, col_idx)
    return None


def find_possible_values(
    grid: tp.List[tp.List[str]], pos: tp.Tuple[int, int]
) -> tp.Set[str]:
    """Вернуть множество всех возможных значений для указанной позиции.

    >>> grid = read_sudoku('puzzles/puzzle1.txt')
    >>> values = find_possible_values(grid, (0, 2))
    >>> set(values) == {'1', '2', '4'}
    True
    >>> values = find_possible_values(grid, (4, 7))
    >>> set(values) == {'2', '5', '9'}
    True
    """
    all_values = set("123456789")
    used = set(get_row(grid, pos)) | set(get_col(grid, pos)) | set(get_block(grid, pos))
    return all_values - used


def solve(grid: tp.List[tp.List[str]]) -> tp.Optional[tp.List[tp.List[str]]]:
    """Поиск решения для указанного пазла.

    >>> grid = read_sudoku('puzzle1.txt')
    >>> solution = solve(grid)
    >>> check_solution(solution)
    True
    """
    pos = find_empty_positions(grid)
    if pos is None:
        return grid
    row, col = pos
    for value in sorted(find_possible_values(grid, pos)):
        grid[row][col] = value
        result = solve(grid)
        if result is not None:
            return result
        grid[row][col] = "."
    return None


def check_solution(solution: tp.List[tp.List[str]]) -> bool:
    """Если решение solution верно, то вернуть True, иначе False."""
    required = set("123456789")
    for row in solution:
        if set(row) != required:
            return False
    for col_idx in range(9):
        col_values = {solution[row_idx][col_idx] for row_idx in range(9)}
        if col_values != required:
            return False
    for block_row in range(0, 9, 3):
        for block_col in range(0, 9, 3):
            block_values = {
                solution[r][c]
                for r in range(block_row, block_row + 3)
                for c in range(block_col, block_col + 3)
            }
            if block_values != required:
                return False
    return True


def generate_sudoku(n: int) -> tp.List[tp.List[str]]:
    """Генерация судоку, заполненного на N элементов.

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
    empty: tp.List[tp.List[str]] = [["."] * 9 for _ in range(9)]
    solution = solve(empty)
    if solution is None:
        raise RuntimeError("Не удалось сгенерировать судоку")
    cells = [(r, c) for r in range(9) for c in range(9)]
    random.shuffle(cells)
    to_remove = max(0, 81 - n)
    for row_idx, col_idx in cells[:to_remove]:
        solution[row_idx][col_idx] = "."
    return solution


def display(grid: tp.List[tp.List[str]]) -> None:
    """Вывести судоку в человекочитаемом виде."""
    for row_idx, row in enumerate(grid):
        if row_idx in (3, 6):
            print("------+------+------")
        parts: tp.List[str] = []
        for col_idx, value in enumerate(row):
            if col_idx > 0:
                parts.append(" ")
            if col_idx in (3, 6):
                parts.append("|")
            parts.append(value)
        print("".join(parts))


def main() -> None:
    """Точка входа: решить пазлы из репозитория."""
    if len(sys.argv) > 1:
        puzzle_files = sys.argv[1:]
    else:
        puzzle_files = [f"puzzle{i}.txt" for i in range(1, 6)]
    for name in puzzle_files:
        path = pathlib.Path(name)
        if not path.exists():
            path = pathlib.Path("puzzles") / name
        if not path.exists():
            print(f"Файл {name} не найден, пропускаем")
            continue
        print(f"\n=== {name} ===")
        grid = read_sudoku(path)
        display(grid)
        print()
        solution = solve(grid)
        if solution is None:
            print("Нет решения")
            continue
        display(solution)
        if check_solution(solution):
            print("Solution is correct")
        else:
            print("Ooops...")
        print()


if __name__ == "__main__":
    main()
