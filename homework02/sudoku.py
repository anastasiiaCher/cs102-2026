import pathlib
import typing as tp

T = tp.TypeVar("T")


def group(values: tp.List[T], n: int) -> tp.List[tp.List[T]]:
    """Сгруппировать значения в списки по n элементов."""
    return [values[i : i + n] for i in range(0, len(values), n)]


def create_grid(puzzle: str) -> tp.List[tp.List[str]]:
    """Создать матрицу 9x9 из строки с пазлом."""
    digits = [c for c in puzzle if c in "123456789."]
    return group(digits, 9)


def read_sudoku(path: tp.Union[str, pathlib.Path]) -> tp.List[tp.List[str]]:
    """Прочитать Судоку из указанного файла."""
    path = pathlib.Path(path)
    with path.open(encoding="utf-8") as f:
        puzzle = f.read()
    return create_grid(puzzle)


def get_row(
    grid: tp.List[tp.List[str]], pos: tp.Tuple[int, int]
) -> tp.List[str]:
    """Возвращает значения строки, указанной в pos."""
    row, _ = pos
    return list(grid[row])


def get_col(
    grid: tp.List[tp.List[str]], pos: tp.Tuple[int, int]
) -> tp.List[str]:
    """Возвращает значения столбца, указанного в pos."""
    _, col = pos
    return [row[col] for row in grid]


def get_block(
    grid: tp.List[tp.List[str]], pos: tp.Tuple[int, int]
) -> tp.List[str]:
    """Возвращает значения квадрата 3x3, в который попадает pos."""
    row, col = pos
    row_start = (row // 3) * 3
    col_start = (col // 3) * 3
    return [
        grid[r][c]
        for r in range(row_start, row_start + 3)
        for c in range(col_start, col_start + 3)
    ]


def find_empty_positions(
    grid: tp.List[tp.List[str]],
) -> tp.Optional[tp.Tuple[int, int]]:
    """Найти первую свободную позицию в пазле."""
    for r, row in enumerate(grid):
        for c, value in enumerate(row):
            if value == ".":
                return (r, c)
    return None


def find_possible_values(
    grid: tp.List[tp.List[str]], pos: tp.Tuple[int, int]
) -> tp.Set[str]:
    """Вернуть множество всех возможных значений для указанной позиции."""
    used = (
        set(get_row(grid, pos))
        | set(get_col(grid, pos))
        | set(get_block(grid, pos))
    )
    return set("123456789") - used


def solve(
    grid: tp.List[tp.List[str]]
) -> tp.Optional[tp.List[tp.List[str]]]:
    """Поиск решения для указанного пазла."""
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
    for col in range(9):
        if {solution[row][col] for row in range(9)} != required:
            return False
    for block_row in range(0, 9, 3):
        for block_col in range(0, 9, 3):
            block = {
                solution[r][c]
                for r in range(block_row, block_row + 3)
                for c in range(block_col, block_col + 3)
            }
            if block != required:
                return False
    return True


def generate_sudoku(n: int) -> tp.List[tp.List[str]]:
    """Генерация судоку, заполненного на n элементов."""
    base = 3
    side = 9
    grid = [
        [
            str((base * (row % base) + row // base + col) % side + 1)
            for col in range(side)
        ]
        for row in range(side)
    ]
    to_remove = max(0, 81 - n)
    order = [(i * 37) % 81 for i in range(81)]
    for idx in order[:to_remove]:
        grid[idx // 9][idx % 9] = "."
    return grid


def display(grid: tp.List[tp.List[str]]) -> None:
    """Вывести судоку в человекочитаемом виде."""
    for r, row in enumerate(grid):
        if r in (3, 6):
            print("------+------+------")
        parts: tp.List[str] = []
        for c, value in enumerate(row):
            if c > 0:
                parts.append(" ")
            if c in (3, 6):
                parts.append("|")
            parts.append(value)
        print("".join(parts))


def main() -> None:
    """Точка входа: решить пазлы из репозитория."""
    puzzle_paths = sorted(pathlib.Path(".").glob("puzzle*.txt"))
    if not puzzle_paths:
        puzzle_paths = sorted(pathlib.Path("puzzles").glob("puzzle*.txt"))
    for path in puzzle_paths:
        print(f"\n=== {path.name} ===")
        grid = read_sudoku(path)
        display(grid)
        print()
        solution = solve(grid)
        if solution is not None and check_solution(solution):
            display(solution)
            print("Solution is correct")
        else:
            print("Ooops...")


if __name__ == "__main__":
    main()
