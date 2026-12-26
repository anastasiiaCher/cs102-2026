import pygame
from life import GameOfLife
from ui import UI


class GUI(UI):
    def __init__(self, life: GameOfLife, cell_size: int = 10, speed: int = 10) -> None:
        super().__init__(life)
        self.cell_size = cell_size
        self.speed = speed
        self.width = life.cols * cell_size
        self.height = life.rows * cell_size
        self.screen = pygame.display.set_mode((self.width, self.height))
        self.paused = False

    def draw_lines(self) -> None:
        for x in range(0, self.width, self.cell_size):
            pygame.draw.line(self.screen, "#c4ced9", (x, 0), (x, self.height))
        for y in range(0, self.height, self.cell_size):
            pygame.draw.line(self.screen, "#c4ced9", (0, y), (self.width, y))

    def draw_grid(self) -> None:
        self.screen.fill("#f5f8fc")
        size = self.cell_size
        for i, row in enumerate(self.life.curr_generation):
            for j, alive in enumerate(row):
                if alive:
                    pygame.draw.rect(self.screen, "#126655", (j * size, i * size, size, size))

    def handle_event(self, event: pygame.event.Event) -> bool:
        if event.type == pygame.QUIT:
            return False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                return False
            if event.key == pygame.K_SPACE:
                self.paused = not self.paused
        if self.paused and event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            x, y = event.pos
            if 0 <= x < self.width and 0 <= y < self.height:
                self.life.curr_generation[y // self.cell_size][x // self.cell_size] ^= 1
        return True

    def run(self) -> None:
        pygame.init()
        clock = pygame.time.Clock()
        try:
            while True:
                if not all(self.handle_event(event) for event in pygame.event.get()):
                    break
                state = "Пауза · ЛКМ меняет клетку" if self.paused else "Жизнь"
                pygame.display.set_caption(f"{state} · {self.life.generations} · Пробел — пауза · Esc — выход")
                self.draw_grid()
                self.draw_lines()
                pygame.display.flip()
                clock.tick(self.speed)
                if self.life.is_max_generations_exceeded:
                    break
                if not self.paused:
                    self.life.step()
                    if not self.life.is_changing:
                        break
        finally:
            pygame.quit()


if __name__ == "__main__":
    GUI(GameOfLife((40, 60)), cell_size=16).run()
