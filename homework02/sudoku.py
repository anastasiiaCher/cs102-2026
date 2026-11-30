"""Решение и генерация судоку."""

import pathlib
import random
import typing as tp

T = tp.TypeVar("T")


def read_sudoku(path: tp.Union[str, pathlib.Path]) -> tp.List[tp.List[str]]:
    """Прочитать Судоку из указанного файла."""
    path = pathlib.Path(path)
    with path.open(encoding="utf-8") as f:
        puzzle = f.read()
    return create_grid(puzzle)


def create_grid(puzzle: str) -> tp.List[tp.List[str]]:
    """Преобразовать строку в игровое поле."""
    digits = [c for c in puzzle if c in "123456789."]
    grid = group(digits, 9)
    return grid


def display(grid: tp.List[tp.List[str]]) -> None:
    """Вывод Судоку."""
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
    """Сгруппировать значения в списки по n элементов."""
    return [values[i : i + n] for i in range(0, len(values), n)]


def get_row(grid: tp.List[tp.List[str]], pos: tp.Tuple[int, int]) -> tp.List[str]:
    """Возвращает все значения указанной строки."""
    return grid[pos[0]]


def get_col(grid: tp.List[tp.List[str]], pos: tp.Tuple[int, int]) -> tp.List[str]:
    """Возвращает все значения указанного столбца."""
    return [row[pos[1]] for row in grid]


def get_block(grid: tp.List[tp.List[str]], pos: tp.Tuple[int, int]) -> tp.List[str]:
    """Возвращает все значения указанного квадрата 3 на 3."""
    row_start = (pos[0] // 3) * 3
    col_start = (pos[1] // 3) * 3

    return [
        grid[row][col]
        for row in range(row_start, row_start + 3)
        for col in range(col_start, col_start + 3)
    ]


def find_empty_positions(
    grid: tp.List[tp.List[str]],
) -> tp.Optional[tp.Tuple[int, int]]:
    """Найти первую свободную позицию в пазле."""
    for i, row in enumerate(grid):
        for j, value in enumerate(row):
            if value == ".":
                return i, j

    return None


def find_possible_values(
    grid: tp.List[tp.List[str]], pos: tp.Tuple[int, int]
) -> tp.Set[str]:
    """Вернуть множество возможных значений для позиции."""
    used = set(get_row(grid, pos) + get_col(grid, pos) + get_block(grid, pos))

    return set("123456789") - used


def solve(
    grid: tp.List[tp.List[str]],
) -> tp.Optional[tp.List[tp.List[str]]]:
    """Решение пазла, заданного в grid."""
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
    """Проверить правильность решения судоку."""
    digits = set("123456789")

    if len(solution) != 9:
        return False

    if any(len(row) != 9 for row in solution):
        return False

    for i in range(9):
        if set(get_row(solution, (i, 0))) != digits:
            return False

        if set(get_col(solution, (0, i))) != digits:
            return False

    for i in range(0, 9, 3):
        for j in range(0, 9, 3):
            if set(get_block(solution, (i, j))) != digits:
                return False

    return True


def generate_sudoku(N: int) -> tp.List[tp.List[str]]:
    """Генерация судоку, заполненного на N элементов."""
    N = max(0, min(N, 81))

    grid = [["." for _ in range(9)] for _ in range(9)]

    grid[0] = random.sample(list("123456789"), 9)

    solution = solve(grid)

    if solution is None:
        raise ValueError("Failed to generate sudoku")

    positions = [(i, j) for i in range(9) for j in range(9)]

    for row, col in random.sample(positions, 81 - N):
        solution[row][col] = "."

    return solution


if __name__ == "__main__":
    for fname in ["puzzle1.txt", "puzzle2.txt", "puzzle3.txt"]:
        puzzle_grid = read_sudoku(fname)
        display(puzzle_grid)
        solved_grid = solve(puzzle_grid)

        if not solved_grid:
            print(f"Puzzle {fname} can't be solved")
        else:
            display(solved_grid)
