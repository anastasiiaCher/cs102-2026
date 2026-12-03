import pathlib
import random
import typing as tp

T = tp.TypeVar("T")


def group(values: tp.List[T], n: int) -> tp.List[tp.List[T]]:
    """
    Сгруппировать значения values в список, состоящий из списков по n элементов

    >>> group([1,2,3,4], 2)
    [[1, 2], [3, 4]]
    >>> group([1,2,3,4,5,6,7,8,9], 3)
    [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    """
    return [values[i:i + n] for i in range(0, len(values), n)]


def create_grid(puzzle: str) -> tp.List[tp.List[str]]:
    digits = [c for c in puzzle if c in "123456789."]
    return group(digits, 9)


def read_sudoku(path: tp.Union[str, pathlib.Path]) -> tp.List[tp.List[str]]:
    """ Прочитать Судоку из указанного файла """
    path = pathlib.Path(path)
    with path.open() as f:
        puzzle = f.read()
    return create_grid(puzzle)


def display(grid: tp.List[tp.List[str]]) -> None:
    """ Вывод Судоку """
    width = 2
    line = "+".join(["-" * (width * 3)] * 3)
    for row in range(9):
        print(
            "".join(
                (grid[row][col] + " " if grid[row][col] != "." else ". ")
                + ("|" if col % 3 == 2 and col < 8 else "")
                for col in range(9)
            )
        )
        if row % 3 == 2 and row < 8:
            print(line)


def get_row(grid: tp.List[tp.List[str]], pos: tp.Tuple[int, int]) -> tp.List[str]:
    """ Возвращает все значения для номера строки, указанной в pos """
    return grid[pos[0]]


def get_col(grid: tp.List[tp.List[str]], pos: tp.Tuple[int, int]) -> tp.List[str]:
    """ Возвращает все значения для номера столбца, указанного в pos """
    return [grid[row][pos[1]] for row in range(len(grid))]


def get_block(grid: tp.List[tp.List[str]], pos: tp.Tuple[int, int]) -> tp.List[str]:
    """ Возвращает все значения из квадрата, в который попадает позиция pos """
    row, col = pos
    block_size = int(len(grid) ** 0.5)
    r0 = (row // block_size) * block_size
    c0 = (col // block_size) * block_size
    return [
        grid[r][c]
        for r in range(r0, r0 + block_size)
        for c in range(c0, c0 + block_size)
    ]


def find_empty_positions(grid: tp.List[tp.List[str]]) -> tp.Optional[tp.Tuple[int, int]]:
    """ Найти первую свободную позицию в пазле """
    for r in range(len(grid)):
        for c in range(len(grid[r])):
            if grid[r][c] == ".":
                return (r, c)
    return None


def find_possible_values(grid: tp.List[tp.List[str]], pos: tp.Tuple[int, int]) -> tp.Set[str]:
    """ Вернуть множество всех возможных значений для указанной позиции """
    n = len(grid)
    all_values = set(str(i) for i in range(1, n + 1))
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
        if solve(grid) is not None:
            return grid
        grid[row][col] = "."
    
    return None


def check_solution(solution: tp.List[tp.List[str]]) -> bool:
    """ Если решение solution верно, то вернуть True, в противном случае False """
    n = len(solution)
    expected = set(str(i) for i in range(1, n + 1))
    block_size = int(n ** 0.5)

    for i in range(n):
        if set(get_row(solution, (i, 0))) != expected:
            return False
        if set(get_col(solution, (0, i))) != expected:
            return False

    for br in range(0, n, block_size):
        for bc in range(0, n, block_size):
            block = {
                solution[r][c]
                for r in range(br, br + block_size)
                for c in range(bc, bc + block_size)
            }
            if block != expected:
                return False

    return True


def generate_sudoku(N: int) -> tp.List[tp.List[str]]:
    """ Генерация судоку заполненного на N элементов """
    grid = [["." for _ in range(9)] for _ in range(9)]
    solved = solve(grid)
    cells = [(r, c) for r in range(9) for c in range(9)]
    random.shuffle(cells)
    to_remove = max(0, min(81, 81 - N))
    for r, c in cells[:to_remove]:
        solved[r][c] = "."
    return solved


if __name__ == "__main__":
    # Этот блок нужен для запуска проверки, когда вы скачаете проект к себе
    for filename in ["puzzle1.txt", "puzzle2.txt", "puzzle3.txt"]:
        try:
            grid = read_sudoku(filename)
            print(f"--- {filename} ---")
            display(grid)
            solution = solve(grid)
            if solution is None:
                print("No solution")
            elif check_solution(solution):
                print("Solution is correct")
            else:
                print("Ooops")
            print()
        except FileNotFoundError:
            pass
