import pathlib
import typing as tp
from random import sample

T = tp.TypeVar("T")
DIGITS = "123456789"


def read_sudoku(path: tp.Union[str, pathlib.Path]) -> tp.List[tp.List[str]]:
    path = pathlib.Path(path)
    with path.open() as f:
        puzzle = f.read()
    return create_grid(puzzle)


def create_grid(puzzle: str) -> tp.List[tp.List[str]]:
    digits = [c for c in puzzle if c in DIGITS + "."]
    grid = group(digits, 9)
    return grid


def display(grid: tp.List[tp.List[str]]) -> None:
    width = 2
    line = "+".join(["-" * (width * 3)] * 3)
    for row in range(9):
        print("".join(grid[row][col].center(width) + ("|" if str(col) in "25" else "") for col in range(9)))
        if str(row) in "25":
            print(line)
    print()


def group(values: tp.List[T], n: int) -> tp.List[tp.List[T]]:
    return [values[i : i + n] for i in range(0, len(values), n)]


def get_row(grid: tp.List[tp.List[str]], pos: tp.Tuple[int, int]) -> tp.List[str]:
    return grid[pos[0]]


def get_col(grid: tp.List[tp.List[str]], pos: tp.Tuple[int, int]) -> tp.List[str]:
    return [row[pos[1]] for row in grid]


def get_block(grid: tp.List[tp.List[str]], pos: tp.Tuple[int, int]) -> tp.List[str]:
    row, col = pos
    start_row = row // 3 * 3
    start_col = col // 3 * 3
    block_rows = grid[start_row : start_row + 3]
    return [value for block_row in block_rows for value in block_row[start_col : start_col + 3]]


def find_empty_positions(grid: tp.List[tp.List[str]]) -> tp.Optional[tp.Tuple[int, int]]:
    for row_index, row in enumerate(grid):
        for col_index, value in enumerate(row):
            if value == ".":
                return row_index, col_index
    return None


def find_possible_values(grid: tp.List[tp.List[str]], pos: tp.Tuple[int, int]) -> tp.Set[str]:
    used = set(get_row(grid, pos) + get_col(grid, pos) + get_block(grid, pos))
    return set(DIGITS) - used


def solve(grid: tp.List[tp.List[str]]) -> tp.Optional[tp.List[tp.List[str]]]:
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
    if len(solution) != 9 or any(len(row) != 9 for row in solution):
        return False

    digits = set(DIGITS)
    for index in range(9):
        if set(get_row(solution, (index, 0))) != digits or set(get_col(solution, (0, index))) != digits:
            return False

    return all(set(get_block(solution, (row, col))) == digits for row in range(0, 9, 3) for col in range(0, 9, 3))


def generate_sudoku(N: int) -> tp.List[tp.List[str]]:
    grid = [["."] * 9 for _ in range(9)]
    grid[0] = sample(DIGITS, 9)
    solve(grid)

    clues = max(0, min(N, 81))
    for index in sample(range(81), 81 - clues):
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
