import pathlib
import random
import typing as tp

T = tp.TypeVar("T")


def read_sudoku(path: tp.Union[str, pathlib.Path]) -> tp.List[tp.List[str]]:
    path = pathlib.Path(path)
    with path.open() as f:
        return create_grid(f.read())


def create_grid(puzzle: str) -> tp.List[tp.List[str]]:
    digits = [c for c in puzzle if c in "123456789."]
    return group(digits, 9)


def display(grid: tp.List[tp.List[str]]) -> None:
    line = "+".join(["-" * 6] * 3)
    for row in range(9):
        cells = (grid[row][col].center(2) + ("|" if str(col) in "25" else "") for col in range(9))
        print("".join(cells))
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
    size = int(len(grid) ** 0.5)
    r0, c0 = (row // size) * size, (col // size) * size
    return [grid[r][c] for r in range(r0, r0 + size) for c in range(c0, c0 + size)]


def find_empty_positions(
    grid: tp.List[tp.List[str]],
) -> tp.Optional[tp.Tuple[int, int]]:
    for i, row in enumerate(grid):
        for j, cell in enumerate(row):
            if cell == ".":
                return (i, j)
    return None


def find_possible_values(grid: tp.List[tp.List[str]], pos: tp.Tuple[int, int]) -> tp.Set[str]:
    used = set(get_row(grid, pos)) | set(get_col(grid, pos))
    used |= set(get_block(grid, pos))
    return set("123456789") - used


def solve(grid: tp.List[tp.List[str]]) -> tp.Optional[tp.List[tp.List[str]]]:
    pos = find_empty_positions(grid)
    if pos is None:
        return grid
    row, col = pos
    for value in find_possible_values(grid, pos):
        grid[row][col] = value
        if solve(grid):
            return grid
    grid[row][col] = "."
    return None


def check_solution(solution: tp.List[tp.List[str]]) -> bool:
    req = set("123456789")
    n = len(solution)
    size = int(n**0.5)
    for i in range(n):
        if set(get_row(solution, (i, 0))) != req:
            return False
        if set(get_col(solution, (0, i))) != req:
            return False
    for r in range(0, n, size):
        for c in range(0, n, size):
            if set(get_block(solution, (r, c))) != req:
                return False
    return True


def generate_sudoku(N: int) -> tp.List[tp.List[str]]:
    base = create_grid("534678912672195348198342567" "859761423426853791713924856" "961537284287419635345286179")
    digits = list("123456789")
    random.shuffle(digits)
    mapping = dict(zip("123456789", digits))
    base = [[mapping[c] for c in row] for row in base]

    rows = list(range(9))
    for band in range(0, 9, 3):
        block = rows[band : band + 3]
        random.shuffle(block)
        rows[band : band + 3] = block
    bands = [0, 3, 6]
    random.shuffle(bands)
    base = [base[rows[b + i]] for b in bands for i in range(3)]

    cols = list(range(9))
    for stack in range(0, 9, 3):
        block = cols[stack : stack + 3]
        random.shuffle(block)
        cols[stack : stack + 3] = block
    stacks = [0, 3, 6]
    random.shuffle(stacks)
    new_cols = [cols[s + i] for s in stacks for i in range(3)]
    base = [[row[c] for c in new_cols] for row in base]

    grid = [row[:] for row in base]
    cells = [(i, j) for i in range(9) for j in range(9)]
    random.shuffle(cells)
    keep = max(0, min(81, N))
    for i, j in cells[keep:]:
        grid[i][j] = "."
    return grid


if __name__ == "__main__":
    for fname in ["puzzle1.txt", "puzzle2.txt", "puzzle3.txt"]:
        grid = read_sudoku(fname)
        display(grid)
        solution = solve(grid)
        if not solution:
            print(f"Puzzle {fname} can't be solved")
        else:
            display(solution)
