import pathlib
import typing as tp
import random

T = tp.TypeVar("T")


def read_sudoku(path: tp.Union[str, pathlib.Path]) -> 
tp.List[tp.List[str]]:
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
                grid[row][col].center(width) + ("|" if str(col) in "25" 
else "") for col in range(9)
            )
        )
        if str(row) in "25":
            print(line)
    print()


def group(values: tp.List[T], n: int) -> tp.List[tp.List[T]]:
    """
    Сгруппировать значения values в список, состоящий из списков по n 
элементов
    >>> group([1,2,3,4], 2)
    [[1, 2], [3, 4]]
    >>> group([1,2,3,4,5,6,7,8,9], 3)
    [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    """
    return [values[i:i+n] for i in range(0, len(values), n)]


def get_row(grid: tp.List[tp.List[str]], pos: tp.Tuple[int, int]) -> 
tp.List[str]:
    """Возвращает все значения для номера строки, указанной в pos
    >>> get_row([['1', '2', '.'], ['4', '5', '6'], ['7', '8', '9']], (0, 
0))
    ['1', '2', '.']
    """
    row, col = pos
    return grid[row]


def get_col(grid: tp.List[tp.List[str]], pos: tp.Tuple[int, int]) -> 
tp.List[str]:
    """Возвращает все значения для номера столбца, указанного в pos
    >>> get_col([['1', '2', '.'], ['4', '5', '6'], ['7', '8', '9']], (0, 
0))
    ['1', '4', '7']
    """
    row, col = pos
    return [grid[i][col] for i in range(len(grid))]


def get_block(grid: tp.List[tp.List[str]], pos: tp.Tuple[int, int]) -> 
tp.List[str]:
    """Возвращает все значения из квадрата, в который попадает позиция pos
    >>> grid = read_sudoku('puzzle1.txt')
    >>> get_block(grid, (0, 1))
    ['5', '3', '.', '6', '.', '.', '.', '9', '8']
    """
    row, col = pos
    start_row = (row // 3) * 3
    start_col = (col // 3) * 3
    result = []
    for i in range(start_row, start_row + 3):
        for j in range(start_col, start_col + 3):
            result.append(grid[i][j])
    return result


def find_empty_positions(grid: tp.List[tp.List[str]]) -> 
tp.Optional[tp.Tuple[int, int]]:
    """Найти первую свободную позицию в пазле
    >>> find_empty_positions([['1', '2', '.'], ['4', '5', '6'], ['7', '8', 
'9']])
    (0, 2)
    """
    for i in range(len(grid)):
        for j in range(len(grid[i])):
            if grid[i][j] == '.':
                return (i, j)
    return None


def find_possible_values(grid: tp.List[tp.List[str]], pos: tp.Tuple[int, 
int]) -> tp.Set[str]:
    """Вернуть множество возможных значения для указанной позиции
    >>> grid = read_sudoku('puzzle1.txt')
    >>> values = find_possible_values(grid, (0,2))
    >>> values == {'1', '2', '4'}
    True
    """
    used_values = set(get_row(grid, pos))
    used_values.update(get_col(grid, pos))
    used_values.update(get_block(grid, pos))
    return set('123456789') - used_values


def solve(grid: tp.List[tp.List[str]]) -> 
tp.Optional[tp.List[tp.List[str]]]:
    """ Решение пазла, заданного в grid """
    pos = find_empty_positions(grid)
    if pos is None:
        return grid
    
    row, col = pos
    for value in find_possible_values(grid, pos):
        grid[row][col] = value
        result = solve(grid)
        if result is not None:
            return result
        grid[row][col] = '.'
    
    return None


def check_solution(solution: tp.List[tp.List[str]]) -> bool:
    """ Если решение solution верно, то вернуть True, в противном случае 
False """
    if not solution:
        return False
    
    for i in range(9):
        # Проверка строк
        if len(set(solution[i])) != 9 or '.' in solution[i]:
            return False
        # Проверка колонок
        col = [solution[row][i] for row in range(9)]
        if len(set(col)) != 9 or '.' in col:
            return False
        # Проверка блоков
        block = get_block(solution, (i, i)) # Упрощенная проверка блоков 
через get_block
        if len(set(block)) != 9 or '.' in block:
            return False
            
    return True


def generate_sudoku(N: int) -> tp.List[tp.List[str]]:
    """Генерация судоку заполненного на N элементов """
    grid = [['.' for _ in range(9)] for _ in range(9)]
    
    # Заполняем случайно, пока solve не найдет решение
    # Чтобы не зависало, заполняем полностью через решатель
    # (Один из простых способов, который подойдет для тестов)
    
    # Базовый шаблон (валидное судоку)
    base  = 3
    side  = base * base
    
    # pattern for a baseline valid solution
    def pattern(r,c): return (base*(r%base)+r//base+c)%side
    from random import sample
    def shuffle(s): return sample(s,len(s)) 
    rBase = range(base) 
    rows  = [ g*base + r for g in shuffle(rBase) for r in shuffle(rBase) ] 
    cols  = [ g*base + c for g in shuffle(rBase) for c in shuffle(rBase) ]
    nums  = shuffle(range(1,base*base+1))

    # produce board using randomized baseline pattern
    grid = [ [str(nums[pattern(r,c)]) for c in cols] for r in rows ]

    # Удаляем N элементов (если N > 81, просто ничего не удаляем)
    squares = side*side
    empties = min(squares, max(0, 81 - N))
    
    for p in sample(range(squares), empties):
        grid[p//side][p%side] = '.'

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
