import pathlib
import random
import typing as tp

T = tp.TypeVar("T")


def read_sudoku(path: tp.Union[str, pathlib.Path]) -> tp.List[tp.List[str]]:
    """ Прочитать Судоку из указанного файла """
    path = pathlib.Path(path)
    with path.open() as f:
        puzzle = f.read()
    return create_grid(puzzle)


def create_grid(puzzle: str) -> tp.List[tp.List[str]]:
    digits = [c for c in puzzle if c in "123456789."]
    grid = group(digits, 9)
    return grid


def display(grid: tp.List[tp.List[str]]) -> None:
    """Вывод Судоку """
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
    return [values[i:i + n] for i in range(0, len(values), n)]


def get_row(grid: tp.List[tp.List[str]], pos: tp.Tuple[int, int]) -> tp.List[str]:
    """ Возвращает все значения для номера строки, указанной в pos """
    return grid[pos[0]]


def get_col(grid: tp.List[tp.List[str]], pos: tp.Tuple[int, int]) -> tp.List[str]:
    """ Возвращает все значения для номера столбца, указанного в pos """
    return [row[pos[1]] for row in grid]


def get_block(grid: tp.List[tp.List[str]], pos: tp.Tuple[int, int]) -> tp.List[str]:
    """ Возвращает все значения из квадрата, в который попадает позиция pos """
    row, col = pos
    start_row = row // 3 * 3
    start_col = col // 3 * 3
    return [
        grid[i][j]
        for i in range(start_row, start_row + 3)
        for j in range(start_col, start_col + 3)
    ]


def find_empty_positions(
    grid: tp.List[tp.List[str]],
) -> tp.Optional[tp.Tuple[int, int]]:
    """ Найти первую свободную позицию в пазле """
    for i in range(len(grid)):
        for j in range(len(grid[i])):
            if grid[i][j] == ".":
                return (i, j)
    return None


def find_possible_values(
    grid: tp.List[tp.List[str]], pos: tp.Tuple[int, int]
) -> tp.Set[str]:
    """ Вернуть множество всех возможных значения для указанной позиции """
    all_values = set("123456789")
    used = set(get_row(grid, pos)) | set(get_col(grid, pos)) | set(get_block(grid, pos))
    return all_values - used


def solve(grid: tp.List[tp.List[str]]) -> tp.Optional[tp.List[tp.List[str]]]:
    """ Поиск решения для указанного пазла """
    pos = find_empty_positions(grid)
    if pos is None:
        return grid
    row, col = pos
    for value in find_possible_values(grid, pos):
        grid[row][col] = value
        result = solve(grid)
        if result is not None:
            return result
    grid[row][col] = "."
    return None


def check_solution(solution: tp.List[tp.List[str]]) -> bool:
    """ Если решение solution верно, то вернуть True, в противном случае False """
    digits = set("123456789")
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
    """ Генерация судоку заполненного на N элементов """
    grid = [["."] * 9 for _ in range(9)]
    first_row = list("123456789")
    random.shuffle(first_row)
    grid[0] = first_row
    result = solve(grid)
    if result is None:
        return grid
    grid = result
    empty_count = 81 - min(N, 81)
    for p in random.sample(range(81), empty_count):
        grid[p // 9][p % 9] = "."
    return grid


if __name__ == "__main__":
    for name in ["puzzle1.txt", "puzzle2.txt", "puzzle3.txt"]:
        path = pathlib.Path(name)
        if not path.exists():
            path = pathlib.Path("puzzles") / name
        grid = read_sudoku(path)
        display(grid)
        solution = solve(grid)
        if solution is None:
            print(f"Puzzle {name} can't be solved")
        else:
            display(solution)
            if check_solution(solution):
                print("Solution is correct")
            else:
                print("Ooops")
