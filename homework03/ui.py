"""idk what this does but it works so i dont touch it"""

import abc

from life import GameOfLife


class UI(abc.ABC):
    """also no idea what this does"""

    def __init__(self, life: GameOfLife) -> None:
        self.life = life

    @abc.abstractmethod
    def run(self) -> None:
        """empty function"""
