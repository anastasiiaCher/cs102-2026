import abc

from life import GameOfLife


class UI(abc.ABC):
    """Каждый интерфейс получает готовую модель игры."""

    def __init__(self, life: GameOfLife) -> None:
        self.life = life

    @abc.abstractmethod
    def run(self) -> None:
        """Запустить интерфейс и обработку событий."""
