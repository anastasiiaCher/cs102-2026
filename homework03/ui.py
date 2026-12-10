import abc

from life import GameOfLife


class UI(abc.ABC):  # абстрактный класс (нужен как общая основа для других интерфейсов гуй и консол)
    def __init__(self, life: GameOfLife) -> None:  # life — объект игры, который мы передаём при создании интерфейса
        self.life = life

    @abc.abstractmethod  # 딸의 클레스가 абстрактный класс의 метод가 없으면 실수 나 поэтому у всех дочерних классов должен быть run
    def run(self) -> None:
        pass
