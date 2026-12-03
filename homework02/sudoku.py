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
    matrix = [values[i * n : (i + 1) * n] for i in range(len(values) // n)]
    return matrix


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
    column = [row[pos[1]] for row in grid]
    return column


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
    start_r = pos[0] // 3 * 3
    start_c = pos[1] // 3 * 3
    block = [grid[row][col] for row in range(start_r, start_r + 3) for col in range(start_c, start_c + 3)]
    return block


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
    row_index = 0
    for row in grid:
        col_index = 0
        for i in row:
            if i == ".":
                empty = (row_index, col_index)
                return empty
            col_index += 1
        row_index += 1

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
    all_values = {"1", "2", "3", "4", "5", "6", "7", "8", "9"}

    used_in_row = set(get_row(grid, pos))
    used_in_col = set(get_col(grid, pos))
    used_in_block = set(get_block(grid, pos))

    return all_values - used_in_row - used_in_col - used_in_block


def solve(grid: tp.List[tp.List[str]]) -> tp.Optional[tp.List[tp.List[str]]]:
    """Решение пазла, заданного в grid"""
    """ Как решать Судоку?
        1. Найти свободную позицию
        2. Найти все возможные значения, которые могут находиться на этой позиции
        3. Для каждого возможного значения:
            3.1. Поместить это значение на эту позицию
            3.2. Продолжить решать оставшуюся часть пазла
    >>> grid = read_sudoku('puzzle1.txt')
    >>> solve(grid)
    [['5', '3', '4', '6', '7', '8', '9', '1', '2'], ['6', '7', '2', '1', '9', '5', '3', '4', '8'], ['1', '9', '8', '3', '4', '2', '5', '6', '7'], ['8', '5', '9', '7', '6', '1', '4', '2', '3'], ['4', '2', '6', '8', '5', '3', '7', '9', '1'], ['7', '1', '3', '9', '2', '4', '8', '5', '6'], ['9', '6', '1', '5', '3', '7', '2', '8', '4'], ['2', '8', '7', '4', '1', '9', '6', '3', '5'], ['3', '4', '5', '2', '8', '6', '1', '7', '9']]
    """
    pos = find_empty_positions(grid)

    if pos is None:
        return grid

    possible_values = find_possible_values(grid, pos)

    for value in possible_values:

        grid[pos[0]][pos[1]] = value
        solution = solve(grid)

        if solution is not None:
            return solution

        else:
            grid[pos[0]][pos[1]] = "."

    else:
        return None


def check_solution(solution: tp.List[tp.List[str]]) -> bool:
    """Если решение solution верно, то вернуть True, в противном случае False"""
    # TODO: Add doctests with bad puzzles

    m = {"1", "2", "3", "4", "5", "6", "7", "8", "9"}

    for r in range(9):
        row_values = get_row(solution, (r, 0))
        if set(row_values) != m:
            return False

    for c in range(9):
        col_values = get_col(solution, (0, c))
        if set(col_values) != m:
            return False

    for r in (0, 3, 6):
        for c in (0, 3, 6):
            block_values = get_block(solution, (r, c))
            if set(block_values) != m:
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

    empty_grid = [["." for _ in range(9)] for _ in range(9)]
    solved_grid = solve(empty_grid)
    assert solved_grid is not None  #
    grid = [row[:] for row in solved_grid]

    positions = [(r, c) for r in range(9) for c in range(9)]
    random.shuffle(positions)

    cells_to_remove = max(0, min(81, 81 - N))

    for i in range(cells_to_remove):
        r, c = positions[i]
        grid[r][c] = "."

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

### измерение на сложных судоку + puzzle1/2/3
import timeit
from datetime import datetime


def read_hard_puzzles(path: str) -> tp.List[tp.List[tp.List[str]]]:
    """Читает файл hard_puzzles.txt и возвращает список сеток 9x9."""
    puzzles = []
    with open(path, "r") as f:
        for line in f:
            line = line.strip()
            if not line or len(line) != 81:
                continue
            digits = [c if c in "123456789" else "." for c in line]
            grid = [digits[i * 9 : (i + 1) * 9] for i in range(9)]
            puzzles.append(grid)
    return puzzles


def measure_puzzle(puzzle: tp.List[tp.List[str]], name: str) -> tp.Tuple[str, float, bool]:
    """Измеряет время решения одного пазла. Возвращает (имя, время, решён)."""

    def test_single():
        grid = [row[:] for row in puzzle]
        return solve(grid)

    t = timeit.timeit(test_single, number=1)
    # Проверяем, решён ли пазл (solve вернул сетку без '.')
    grid_copy = [row[:] for row in puzzle]
    solution = solve(grid_copy)
    solved = solution is not None
    return (name, t, solved)


# Собираем все пазлы для тестирования
test_cases = []

# 1. Первые 5 сложных судоку
hard_puzzles = read_hard_puzzles("hard_puzzles.txt")
for i in range(min(5, len(hard_puzzles))):
    test_cases.append((hard_puzzles[i], f"hard_puzzles №{i+1} (первый)"))

# 2. Последние 5 сложных судоку
for i in range(max(0, len(hard_puzzles) - 5), len(hard_puzzles)):
    test_cases.append((hard_puzzles[i], f"hard_puzzles №{i+1} (последний)"))

# 3. puzzle1.txt, puzzle2.txt, puzzle3.txt
for fname in ["puzzle1.txt", "puzzle2.txt", "puzzle3.txt"]:
    try:
        grid = read_sudoku(fname)
        test_cases.append((grid, fname))
    except FileNotFoundError:
        print(f"⚠ Файл {fname} не найден, пропускаем")

# Формируем результаты
results = []
print(f"=== Замер времени ({len(test_cases)} пазлов) ===\n")

for puzzle, name in test_cases:
    print(f"Решаю {name}...", end=" ", flush=True)
    name_result, t, solved = measure_puzzle(puzzle, name)
    status = "✓" if solved else "✗ (не решён)"
    print(f"{t:.4f} сек {status}")
    results.append((name_result, t, solved))

# Выводим итоговую статистику
total_time = sum(t for _, t, _ in results)
solved_count = sum(1 for _, _, s in results if s)
avg_time = total_time / len(results) if results else 0

print(f"\n=== Итого ===")
print(f"Всего пазлов: {len(results)}")
print(f"Решено: {solved_count}/{len(results)}")
print(f"Общее время: {total_time:.3f} секунд")
print(f"Среднее время на пазл: {avg_time:.4f} секунд")

# Записываем результаты в файл с датой
timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
filename = f"sudoku_timing_{timestamp}.txt"

with open(filename, "w", encoding="utf-8") as f:
    f.write(f"=== Замер времени работы solve ===\n")
    f.write(f"Дата: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
    f.write(f"Скрипт: {'sudoku.py' if 'check_corner_frame_invariant' not in globals() else 'sudoku_copy.py'}\n\n")

    f.write(f"{'Пазл':<35} {'Время (сек)':<15} {'Статус'}\n")
    f.write("-" * 60 + "\n")
    for name, t, solved in results:
        status = "решён" if solved else "НЕ решён"
        f.write(f"{name:<35} {t:<15.4f} {status}\n")

    f.write("\n" + "=" * 60 + "\n")
    f.write(f"Всего пазлов: {len(results)}\n")
    f.write(f"Решено: {solved_count}/{len(results)}\n")
    f.write(f"Общее время: {total_time:.3f} секунд\n")
    f.write(f"Среднее время на пазл: {avg_time:.4f} секунд\n")

print(f"\n✓ Результаты сохранены в файл: {filename}")
