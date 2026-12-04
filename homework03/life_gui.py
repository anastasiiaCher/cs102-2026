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
        self.paused = False
        self.screen: pygame.Surface

    def draw_lines(self) -> None:
        black = pygame.Color("black")
        for x in range(0, self.width, self.cell_size):
            pygame.draw.line(self.screen, black, (x, 0), (x, self.height))
        for y in range(0, self.height, self.cell_size):
            pygame.draw.line(self.screen, black, (0, y), (self.width, y))

    def draw_grid(self) -> None:
        self.screen.fill(pygame.Color("white"))
        green = pygame.Color("green")
        size = self.cell_size
        for row, values in enumerate(self.life.curr_generation):
            for col, alive in enumerate(values):
                if alive:
                    pygame.draw.rect(self.screen, green, (col * size, row * size, size, size))

    def run(self) -> None:
        pygame.display.init()
        try:
            self.screen = pygame.display.set_mode((self.width, self.height))
            clock = pygame.time.Clock()
            edited = False
            while True:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        return
                    if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                        self.paused = not self.paused
                    if self.paused and event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                        x, y = event.pos
                        row, col = y // self.cell_size, x // self.cell_size
                        if 0 <= row < self.life.rows and 0 <= col < self.life.cols:
                            cells = self.life.curr_generation[row]
                            cells[col] = 1 - cells[col]
                            edited = True

                status = "пауза" if self.paused else "запуск"
                if self.life.is_max_generations_exceeded:
                    status = "достигнут лимит"
                elif not self.paused and not (edited or self.life.is_changing):
                    status = "поле стабильно"
                pygame.display.set_caption(f"Жизнь — поколение {self.life.generations} — {status}")
                self.draw_grid()
                self.draw_lines()
                pygame.display.flip()

                if not self.paused and (edited or self.life.is_changing) and not self.life.is_max_generations_exceeded:
                    self.life.step()
                    edited = False
                clock.tick(self.speed)
        finally:
            pygame.quit()


if __name__ == "__main__":
    GUI(GameOfLife((48, 64))).run()
