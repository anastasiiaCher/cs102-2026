import abc

from life import GameOfLife


class UI(abc.ABC):
    def __init__(self, life: GameOfLife) -> None:
        self.life = life

    @abc.abstractmethod
    def run(self) -> None:
        raise NotImplementedError(
            "Этот метод должен быть переопределен в дочернем классе"
        )
