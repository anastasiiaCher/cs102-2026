from life import GameOfLife
from life_gui import GUI

life = GameOfLife((50, 50), max_generations=1000)  # Поле 50x50
ui = GUI(life, cell_size=10, speed=10)
ui.run()
