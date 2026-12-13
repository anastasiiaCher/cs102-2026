import pygame
from life import GameOfLife
from pygame.locals import K_ESCAPE, K_SPACE, KEYDOWN, MOUSEBUTTONDOWN, QUIT
from ui import UI


class GUI(UI):
    def __init__(self, life: GameOfLife, cell_size: int = 10, speed: int = 10) -> None:
        super().__init__(life)
        if cell_size < 1 or speed < 1:
            raise ValueError("Размер клетки и скорость должны быть положительными")
        self.cell_size = cell_size
        self.speed = speed
        self.width = life.cols * cell_size
        self.height = life.rows * cell_size
        self.screen_size = self.width, self.height
        self.screen = pygame.display.set_mode(self.screen_size)
        self.paused = False

    def draw_lines(self) -> None:
        if self.cell_size == 1:
            return
        for x in range(0, self.width, self.cell_size):
            pygame.draw.line(self.screen, "black", (x, 0), (x, self.height))
        for y in range(0, self.height, self.cell_size):
            pygame.draw.line(self.screen, "black", (0, y), (self.width, y))

    def draw_grid(self) -> None:
        self.screen.fill("white")
        size = self.cell_size
        for row, line in enumerate(self.life.curr_generation):
            for col, alive in enumerate(line):
                if alive:
                    pygame.draw.rect(self.screen, "green", (col * size, row * size, size, size))

    def handle_event(self, event: pygame.event.Event) -> bool:
        if event.type == QUIT:
            return False
        if event.type == KEYDOWN:
            if event.key == K_ESCAPE:
                return False
            if event.key == K_SPACE:
                self.paused = not self.paused
        if self.paused and event.type == MOUSEBUTTONDOWN and event.button == 1:
            x, y = event.pos
            if 0 <= x < self.width and 0 <= y < self.height:
                row, col = y // self.cell_size, x // self.cell_size
                self.life.curr_generation[row][col] ^= 1
        return True

    def run(self) -> None:
        clock = pygame.time.Clock()
        try:
            while True:
                for event in pygame.event.get():
                    if not self.handle_event(event):
                        return

                hint = "Пробел — пауза"
                if self.paused:
                    hint = "Пауза · ЛКМ — изменить клетку · Пробел — продолжить"
                title = f"Жизнь · Поколение {self.life.generations} · {hint} · Esc — выход"
                pygame.display.set_caption(title)
                self.draw_grid()
                self.draw_lines()
                pygame.display.flip()
                if self.paused:
                    clock.tick(30)
                    continue
                clock.tick(self.speed)
                if self.life.is_max_generations_exceeded or not self.life.is_changing:
                    return
                self.life.step()
        finally:
            pygame.display.quit()


if __name__ == "__main__":
    GUI(GameOfLife((48, 64)), cell_size=14).run()
