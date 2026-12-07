import argparse

from console import Console
from gui import GUI
from life import GameOfLife

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--console", action="store_true")
    args = parser.parse_args()

    life = GameOfLife(size=(24, 80), randomize=True)

    if args.console:
        app = Console(life)
    else:
        app = GUI(life)

    app.run()
