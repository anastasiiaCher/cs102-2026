"""
Контракты для UI.
"""

import abc

from life import GameOfLife


class UI(abc.ABC):
    """Класс для игры в жизнь в графической оболочке"""

    def __init__(self, life: GameOfLife) -> None:
        self.life = life

    @abc.abstractmethod
    def run(self) -> None:
        """Запустить игру"""
