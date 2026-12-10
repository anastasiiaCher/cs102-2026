"""my magnum opus"""

import pygame

from life import GameOfLife
from ui import UI


class GUI(UI):
    """the magic happens here"""

    def __init__(self, life: GameOfLife, cell_size: int = 10, speed: int = 10) -> None:
        super().__init__(life)
        self.cell_size = cell_size
        self.speed = speed
        self.hud_height = 44

        self.width = self.life.cols * self.cell_size
        self.height = self.life.rows * self.cell_size + self.hud_height
        self.screen_size = self.width, self.height
        self.screen = pygame.display.set_mode(self.screen_size)

    def draw_lines(self) -> None:
        """copied from previous stuff"""

        for x in range(0, self.width, self.cell_size):
            pygame.draw.line(
                self.screen,
                pygame.Color("black"),
                (x, self.hud_height),
                (x, self.height),
            )
        for y in range(self.hud_height, self.height, self.cell_size):
            pygame.draw.line(
                self.screen, pygame.Color("black"), (0, y), (self.width, y)
            )

    def draw_grid(self) -> None:
        """same BUT adds hud height to the window height"""

        for row in range(self.life.rows):
            for col in range(self.life.cols):
                color = (
                    pygame.Color("green")
                    if self.life.curr_generation[row][col] == 1
                    else pygame.Color("white")
                )
                pygame.draw.rect(
                    self.screen,
                    color,
                    (
                        col * self.cell_size,
                        row * self.cell_size + self.hud_height,
                        self.cell_size,
                        self.cell_size,
                    ),
                )

    def draw_menu(self) -> dict[str, pygame.Rect]:
        """draws the menu of the game"""

        self.screen.fill((0, 0, 0))

        title_font = pygame.font.SysFont("lucidaconsole", 64)
        sub_font = pygame.font.SysFont("lucidaconsole", 32)
        btn_font = pygame.font.SysFont("lucidaconsole", 24)

        t1 = title_font.render("Conway's", True, (255, 255, 255))
        t2 = sub_font.render("game of life", True, (255, 255, 255))
        self.screen.blit(t1, t1.get_rect(center=(self.width // 2, 55)))
        self.screen.blit(t2, t2.get_rect(center=(self.width // 2, 120)))

        items = [
            ("empty", "Start empty", (170, 230, 30)),
            ("random", "Start random", (170, 230, 30)),
            ("quit", "Quit", (150, 20, 30)),
        ]

        buttons: dict[str, pygame.Rect] = {}
        btn_w, btn_h = 220, 48
        start_y = 195
        gap = 66

        for i, (key, label, border_color) in enumerate(items):
            rect = pygame.Rect(0, 0, btn_w, btn_h)
            rect.center = (self.width // 2, start_y + i * gap)
            buttons[key] = rect

            pygame.draw.rect(self.screen, (0, 0, 0), rect)
            pygame.draw.rect(self.screen, border_color, rect, width=5)

            txt = btn_font.render(label, True, (255, 255, 255))
            self.screen.blit(txt, txt.get_rect(center=rect.center))

        credit_font = pygame.font.SysFont("fixedsys", 18)
        credit = credit_font.render("by derQuasaR", True, (90, 90, 90))
        self.screen.blit(
            credit,
            credit.get_rect(bottomright=(self.width - 12, self.height - 10)),
        )

        return buttons

    def draw_hud(self, paused: bool) -> dict[str, pygame.Rect]:
        """draws the top bar in the game itself with all the buttons"""

        pygame.draw.rect(self.screen, (0, 0, 0), (0, 0, self.width, self.hud_height))
        font = pygame.font.SysFont("fixedsys", 22)

        max_gen = (
            "inf"
            if self.life.max_generations == float("inf")
            else str(int(self.life.max_generations or 0))
        )
        gen_text = f"{self.life.generations} / {max_gen}"

        items = [
            ("pause", "", 44, True),
            ("next", "NEXT", 76, paused),
            ("counter", gen_text, 120, True),
            ("menu", "MENU", 76, True),
        ]

        hud_buttons: dict[str, pygame.Rect] = {}
        box_h = 30
        y_top = (self.hud_height - box_h) // 2
        x_cursor = 12
        gap = 12

        for key, label, box_w, active in items:
            if key == "menu":
                x_cursor = self.width - box_w - 12

            rect = pygame.Rect(x_cursor, y_top, box_w, box_h)
            hud_buttons[key] = rect

            color = (255, 255, 255) if active else (110, 110, 110)
            pygame.draw.rect(self.screen, color, rect, width=2)

            if key == "pause":
                cx, cy = rect.center
                if paused:
                    pygame.draw.polygon(
                        self.screen,
                        color,
                        [(cx - 5, cy - 7), (cx - 5, cy + 7), (cx + 7, cy)],
                    )
                else:
                    pygame.draw.rect(self.screen, color, (cx - 6, cy - 7, 4, 14))
                    pygame.draw.rect(self.screen, color, (cx + 2, cy - 7, 4, 14))
            else:
                txt = font.render(label, True, color)
                self.screen.blit(txt, txt.get_rect(center=rect.center))

            x_cursor += box_w + gap

        if self.life.is_max_generations_exceeded:
            warn_font = pygame.font.SysFont("lucidaconsole", 16)
            mid_x = (hud_buttons["counter"].right + hud_buttons["menu"].left) // 2
            warn_txt = warn_font.render("Limit reached", True, (220, 40, 40))
            self.screen.blit(
                warn_txt,
                warn_txt.get_rect(center=(mid_x, self.hud_height // 2)),
            )

        return hud_buttons

    def run(self) -> None:
        """runs the code"""

        pygame.init()
        clock = pygame.time.Clock()
        pygame.display.set_caption("Game of Life")
        self.screen.fill(pygame.Color("white"))

        running = True
        paused = False
        state = "menu"
        buttons: dict[str, pygame.Rect] = {}
        hud_buttons: dict[str, pygame.Rect] = {}

        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif state == "menu" and event.type == pygame.MOUSEBUTTONDOWN:
                    if buttons.get("empty") and buttons["empty"].collidepoint(
                        event.pos
                    ):
                        self.life.curr_generation = self.life.create_grid(
                            randomize=False
                        )
                        self.life.prev_generation = self.life.create_grid(
                            randomize=False
                        )
                        self.life.generations = 1
                        paused = True
                        state = "game"
                    elif buttons.get("random") and buttons["random"].collidepoint(
                        event.pos
                    ):
                        self.life.curr_generation = self.life.create_grid(
                            randomize=True
                        )
                        self.life.prev_generation = self.life.create_grid(
                            randomize=False
                        )
                        self.life.generations = 1
                        paused = False
                        state = "game"
                    elif buttons.get("quit") and buttons["quit"].collidepoint(
                        event.pos
                    ):
                        running = False
                elif state == "game":
                    if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                        paused = not paused
                    elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                        state = "menu"
                    elif event.type == pygame.MOUSEBUTTONDOWN:
                        x, y = event.pos
                        if y < self.hud_height:
                            if hud_buttons.get("pause") and hud_buttons[
                                "pause"
                            ].collidepoint(event.pos):
                                paused = not paused
                            elif (
                                paused
                                and hud_buttons.get("next")
                                and hud_buttons["next"].collidepoint(event.pos)
                            ):
                                self.life.step()
                            elif hud_buttons.get("menu") and hud_buttons[
                                "menu"
                            ].collidepoint(event.pos):
                                state = "menu"
                        elif paused:
                            row = (y - self.hud_height) // self.cell_size
                            col = x // self.cell_size
                            self.life.curr_generation[row][col] = (
                                1 - self.life.curr_generation[row][col]
                            )
                            self.life.prev_generation = self.life.create_grid(
                                randomize=False
                            )

            if state == "menu":
                buttons = self.draw_menu()
            else:
                self.draw_grid()
                self.draw_lines()
                hud_buttons = self.draw_hud(paused)
                if not paused:
                    if (
                        self.life.is_changing
                        and not self.life.is_max_generations_exceeded
                    ):
                        self.life.step()
                    else:
                        paused = True

            pygame.display.flip()
            clock.tick(self.speed)
        pygame.quit()


if __name__ == "__main__":
    game = GameOfLife((15, 20), max_generations=100)
    gui = GUI(game, cell_size=30, speed=5)
    gui.run()
