import abc

from life import GameOfLife


class UI(abc.ABC):  # pylint: disable=too-few-public-methods
    def __init__(self, life: GameOfLife) -> None:
        self.life = life

    @abc.abstractmethod
    def run(self) -> None:
        pass
