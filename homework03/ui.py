"""Базовый класс пользовательского интерфейса."""

import abc

from life import GameOfLife


class UI(abc.ABC):
    """Абстрактный интерфейс игры."""

    def __init__(self, life: GameOfLife) -> None:
        self.life = life

    @abc.abstractmethod
    def run(self) -> None:
        """Абстрактный интерфейс игры."""
        pass
