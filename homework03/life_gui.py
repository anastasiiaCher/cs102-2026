import pygame
from life import GameOfLife
from ui import UI


class GUI(UI):
    def __init__(self, life: GameOfLife, cell_size: int = 10, speed: int = 10) -> None:
        super().__init__(life)
        if cell_size <= 0 or speed <= 0:
            raise ValueError("Размер клетки и скорость должны быть положительными")
        self.cell_size = cell_size
        self.speed = speed
        self.width = life.cols * cell_size
        self.height = life.rows * cell_size
        self.screen = pygame.display.set_mode((self.width, self.height))
        self.paused = False

    def draw_lines(self) -> None:
        """Рисует границы клеток поверх поля."""
        for x in range(0, self.width, self.cell_size):
            pygame.draw.line(self.screen, pygame.Color("black"), (x, 0), (x, self.height))
        for y in range(0, self.height, self.cell_size):
            pygame.draw.line(self.screen, pygame.Color("black"), (0, y), (self.width, y))

    def draw_grid(self) -> None:
        """Закрашивает живые клетки зелёным, мёртвые — белым."""
        for row in range(self.life.rows):
            for col in range(self.life.cols):
                color = "green" if self.life.curr_generation[row][col] else "white"
                rect = (col * self.cell_size, row * self.cell_size, self.cell_size, self.cell_size)
                pygame.draw.rect(self.screen, pygame.Color(color), rect)

    def handle_event(self, event: pygame.event.Event) -> bool:
        """Обрабатывает выход, паузу и изменение клетки щелчком мыши."""
        if event.type == pygame.QUIT:
            return False
        if event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_ESCAPE, pygame.K_q):
                return False
            if event.key == pygame.K_SPACE:
                self.paused = not self.paused
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and self.paused:
            x, y = event.pos
            row, col = y // self.cell_size, x // self.cell_size
            if 0 <= row < self.life.rows and 0 <= col < self.life.cols:
                self.life.curr_generation[row][col] = 1 - self.life.curr_generation[row][col]
        return True

    def run(self) -> None:
        """Запускает игру; пробел — пауза, щелчок на паузе — изменить клетку."""
        pygame.init()
        clock = pygame.time.Clock()
        running = True
        try:
            while running:
                for event in pygame.event.get():
                    if not self.handle_event(event):
                        running = False
                        break
                if not running:
                    break
                if self.life.is_max_generations_exceeded:
                    self.paused = True
                state = "paused" if self.paused else "running"
                pygame.display.set_caption(f"Game of Life — {state}, generation {self.life.generations} | Space / Q")
                self.draw_grid()
                self.draw_lines()
                pygame.display.flip()
                if not self.paused:
                    self.life.step()
                    if not self.life.is_changing:
                        self.paused = True
                clock.tick(self.speed)
        finally:
            pygame.quit()


if __name__ == "__main__":
    GUI(GameOfLife((24, 32)), cell_size=20).run()
