import curses

from life import GameOfLife
from ui import UI


class Console(UI):
    def __init__(self, life: GameOfLife) -> None:
        super().__init__(life)

    def draw_borders(self, screen) -> None:
        """ Отобразить рамку. """
        screen.border(0)

    def draw_grid(self, screen) -> None:
        """ Отобразить состояние клеток. """
        for row in range(self.life.rows):
            for col in range(self.life.cols):
                # Проверяем границы терминала, чтобы не вызывать ошибку curses
                if row + 1 < self.life.rows + 1 and col + 1 < self.life.cols + 1:
                    char = '*' if self.life.curr_generation[row][col] == 1 else ' '
                    try:
                        screen.addch(row + 1, col + 1, char)
                    except curses.error:
                        pass

    def run(self) -> None:
        screen = curses.initscr()
        screen = curses.initscr()
        curses.curs_set(0)  # Скрыть мигающий курсор
        screen.nodelay(True)  # Не блокировать выполнение при ожидании ввода клавиши
        
        while (
            self.life.is_changing
            and not self.life.is_max_generations_exceeded
        ):
            # Проверяем нажатие клавиши для выхода (например, 'q')
            key = screen.getch()
            if key == ord('q'):
                break

            screen.clear()
            self.draw_borders(screen)
            self.draw_grid(screen)
            screen.refresh()
            
            self.life.step()
            curses.napms(200)  # Задержка в миллисекундах между поколениями

        curses.endwin()
