from life import GameOfLife
from life_console import Console

if __name__ == "__main__":
    # Поле 20x40 (строки х столбцы), чтобы влезло в окно терминала
    life = GameOfLife((20, 40), max_generations=200)
    ui = Console(life)
    ui.run()
