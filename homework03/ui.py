import abc

from life import GameOfLife


# Общий базовый класс для окна и консоли.
class UI(abc.ABC):
    def __init__(self, life: GameOfLife) -> None:
        # Сохраняем переданную игру, чтобы интерфейс мог читать поле и вызывать step().
        self.life = life

    # Каждый конкретный интерфейс должен определить свой run(): окно и терминал запускаются по-разному.
    @abc.abstractmethod
    def run(self) -> None:
        pass
