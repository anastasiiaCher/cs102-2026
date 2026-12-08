import curses
from life import GameOfLife
from ui import UI


class Console(UI):
    def __init__(self, life: GameOfLife) -> None:
        super().__init__(life)

    def draw_borders(self, screen) -> None:
        """ Отобразить рамку. """
        screen.border('|', '|', '-', '-', '+', '+', '+', '+')

    def draw_grid(self, screen) -> None:
        """ Отобразить состояние клеток. """
        for i in range(self.life.rows):
            for j in range(self.life.cols):
                # Живая клетка - 'O', мертвая - пробел
                char = 'O' if self.life.curr_generation[i][j] == 1 else ' '
                try:
                    screen.addstr(i + 1, j + 1, char)
                except curses.error:
                    pass  # Игнорируем ошибки выхода за границы экрана

    def run(self) -> None:
        screen = curses.initscr()
        curses.curs_set(0)  # Скрываем курсор
        screen.nodelay(1)   # Не блокировать выполнение в ожидании ввода
        screen.timeout(100) # Обновление каждые 100 мс (10 кадров в секунду)

        try:
            while self.life.is_changing and not self.life.is_max_generations_exceeded:
                screen.clear()
                self.draw_borders(screen)
                self.draw_grid(screen)
                screen.refresh()

                # Проверка на нажатие клавиши выхода
                key = screen.getch()
                if key == ord('q') or key == 27: # 27 - это код клавиши Esc
                    break
                    
                self.life.step()
        finally:
            curses.endwin()


if __name__ == "__main__":
    # Создаем игру размером 24x80 (как в примере задания)
    life = GameOfLife((24, 80), max_generations=50)
    ui = Console(life)
    ui.run()