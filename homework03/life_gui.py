import typing as tp

import pygame
from pygame.locals import *

from life import GameOfLife
from ui import UI


class GUI(UI):
    def __init__(
        self,
        life: GameOfLife,
        cell_size: int = 10,
        speed: int = 10
    ) -> None:
        super().__init__(life)

        self.cell_size = cell_size
        self.speed = speed

        self.width = life.cols * cell_size
        self.height = life.rows * cell_size

        pygame.init()
        self.screen = pygame.display.set_mode((self.width, self.height))
        self.clock = pygame.time.Clock()

        self.paused = False
        self._last_painted_cell: tp.Optional[tp.Tuple[int, int]] = None

    def _cell_from_pos(self, pos: tp.Tuple[int, int]) -> tp.Optional[tp.Tuple[int, int]]:
        """Вернуть (row, col) по координатам мыши или None."""
        x, y = pos
        col = x // self.cell_size
        row = y // self.cell_size

        if 0 <= row < self.life.rows and 0 <= col < self.life.cols:
            return row, col
        return None

    def _toggle_cell(self, row: int, col: int) -> None:
        self.life.curr_generation[row][col] ^= 1

    def _set_cell(self, row: int, col: int, value: int) -> None:
        self.life.curr_generation[row][col] = value

    def _sync_prev_generation(self) -> None:
        """Синхронизировать предыдущее поколение с текущим."""
        self.life.prev_generation = [
            row[:] for row in self.life.curr_generation
        ]

    def draw_lines(self) -> None:
        for x in range(0, self.width, self.cell_size):
            pygame.draw.line(
                self.screen,
                pygame.Color("black"),
                (x, 0),
                (x, self.height)
            )

        for y in range(0, self.height, self.cell_size):
            pygame.draw.line(
                self.screen,
                pygame.Color("black"),
                (0, y),
                (self.width, y)
            )

    def draw_grid(self) -> None:
        for row in range(self.life.rows):
            for col in range(self.life.cols):
                color = (
                    pygame.Color("green")
                    if self.life.curr_generation[row][col]
                    else pygame.Color("white")
                )

                rect = pygame.Rect(
                    col * self.cell_size,
                    row * self.cell_size,
                    self.cell_size,
                    self.cell_size
                )
                pygame.draw.rect(self.screen, color, rect)

    def _update_caption(self) -> None:
        if self.life.is_max_generations_exceeded:
            status = "MAX GENERATIONS"
        elif self.paused:
            status = "PAUSED"
        else:
            status = "RUNNING"

        pygame.display.set_caption(
            f"Game of Life | gen {self.life.generations} | {status} | "
            f"Space: pause, N: step, R: random, C: clear, "
            f"LMB/RMB: edit on pause, Esc: quit"
        )

    def _handle_events(self) -> bool:
        """Обработать события. Вернуть False, если игру нужно завершить."""
        for event in pygame.event.get():
            if event.type == QUIT:
                return False

            elif event.type == KEYDOWN:
                if event.key in (K_ESCAPE, K_q):
                    return False

                elif event.key == K_SPACE:
                    if not self.life.is_max_generations_exceeded:
                        self.paused = not self.paused

                elif event.key == K_n and self.paused:
                    if not self.life.is_max_generations_exceeded:
                        self.life.step()

                elif event.key == K_r:
                    self.life.curr_generation = self.life.create_grid(
                        randomize=True
                    )
                    self.life.generations = 1
                    self._sync_prev_generation()
                    self.paused = False

                elif event.key == K_c and self.paused:
                    self.life.curr_generation = self.life.create_grid(
                        randomize=False
                    )
                    self._sync_prev_generation()

            elif event.type == MOUSEBUTTONDOWN and self.paused:
                cell = self._cell_from_pos(event.pos)
                if cell is not None:
                    row, col = cell

                    if event.button == 1:
                        self._toggle_cell(row, col)
                        self._last_painted_cell = (row, col)

                    elif event.button == 3:
                        self._set_cell(row, col, 0)

            elif event.type == MOUSEBUTTONUP:
                self._last_painted_cell = None

        # Перетаскивание мышью на паузе
        if self.paused and pygame.mouse.get_pressed()[0]:
            cell = self._cell_from_pos(pygame.mouse.get_pos())
            if cell is not None and cell != self._last_painted_cell:
                row, col = cell
                self._toggle_cell(row, col)
                self._last_painted_cell = (row, col)

        return True

    def run(self) -> None:
        running = True

        try:
            while running:
                running = self._handle_events()

                if not running:
                    break

                if (
                    not self.paused
                    and not self.life.is_max_generations_exceeded
                ):
                    if self.life.is_changing:
                        self.life.step()
                    else:
                        self.paused = True

                self.screen.fill(pygame.Color("white"))
                self.draw_grid()
                self.draw_lines()
                self._update_caption()

                pygame.display.flip()
                self.clock.tick(self.speed)

        finally:
            pygame.quit()


if __name__ == "__main__":
    life = GameOfLife((24, 80), randomize=True, max_generations=100)
    GUI(life, cell_size=10, speed=10).run()
