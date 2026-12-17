import pathlib

from life import GameOfLife


def make(grid):
    life = GameOfLife((len(grid), len(grid[0])), randomize=False)
    life.curr_generation = [r[:] for r in grid]
    return life


def test_create_grid():
    life = GameOfLife((3, 4), randomize=False)
    assert life.curr_generation == [[0] * 4 for _ in range(3)]
    assert len(GameOfLife((5, 6)).curr_generation[0]) == 6


def test_neighbours_corner_and_center():
    life = make([[1, 1, 1], [1, 0, 1], [1, 1, 1]])
    assert len(life.get_neighbours((0, 0))) == 3
    assert sum(life.get_neighbours((1, 1))) == 8


def test_blinker():
    life = make([[0, 0, 0], [1, 1, 1], [0, 0, 0]])
    life.step()
    assert life.curr_generation == [[0, 1, 0], [0, 1, 0], [0, 1, 0]]
    life.step()
    assert life.curr_generation == [[0, 0, 0], [1, 1, 1], [0, 0, 0]]


def test_still_life_not_changing():
    life = make([[1, 1], [1, 1]])
    life.step()
    assert not life.is_changing


def test_max_generations():
    life = GameOfLife((3, 3), max_generations=3)
    assert not life.is_max_generations_exceeded
    life.step()
    life.step()
    assert life.is_max_generations_exceeded


def test_save_and_load(tmp_path: pathlib.Path):
    life = make([[0, 1, 0], [1, 0, 1]])
    f = tmp_path / "x.txt"
    life.save(f)
    assert GameOfLife.from_file(f).curr_generation == life.curr_generation


def test_glider_moves():
    life = make(
        [
            [0, 0, 0, 0, 0, 0],
            [0, 0, 1, 0, 0, 0],
            [0, 0, 0, 1, 0, 0],
            [0, 1, 1, 1, 0, 0],
            [0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0],
        ]
    )
    for _ in range(4):
        life.step()
    # глайдер за 4 шага сдвигается на (1, 1)
    assert life.curr_generation == [
        [0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0],
        [0, 0, 0, 1, 0, 0],
        [0, 0, 0, 0, 1, 0],
        [0, 0, 1, 1, 1, 0],
        [0, 0, 0, 0, 0, 0],
    ]
