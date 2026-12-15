import pygame
class Renderer:
    def __init__(self, problem, tile_size=60):
        self.problem = problem
        self.tile_size = tile_size

        self.margin = 20
        self.info_height = 90

        positions = (
            problem.walls
            | problem.floor
            | problem.goals
        )

        max_row = 0
        max_col = 0

        for row, col in positions:
            max_row = max(max_row, row)
            max_col = max(max_col, col)

        self.rows = max_row + 1
        self.cols = max_col + 1

        self.width = (
            self.cols * self.tile_size
            + self.margin * 2
        )

        self.height = (
            self.rows * self.tile_size
            + self.margin * 2
            + self.info_height
        )

        self.screen = pygame.display.set_mode(
            (self.width, self.height)
        )

        pygame.display.set_caption(
            "Sokoban - Competitive 2 Agents"
        )

        self.font = pygame.font.SysFont(
            "arial", 22
        )

        self.small_font = pygame.font.SysFont(
            "arial", 18
        )

    def _tile_rect(self, position):
        row, col = position

        x = (
            self.margin
            + col * self.tile_size
        )

        y = (
            self.margin
            + row * self.tile_size
        )

        return pygame.Rect(
            x,
            y,
            self.tile_size,
            self.tile_size
        )

    def draw(
        self,
        state,
        step_count=0,
        max_steps=0
    ):
        self.screen.fill(
            (245, 245, 245)
        )

        pos1, pos2, boxes, box_owner = state

        self._draw_board()
        self._draw_goals()
        self._draw_boxes(
            boxes,
            box_owner
        )

        self._draw_agent(
            pos1,
            (60, 110, 200),
            "1"
        )

        self._draw_agent(
            pos2,
            (200, 70, 70),
            "2"
        )

        self._draw_info(
            box_owner,
            step_count,
            max_steps
        )

        pygame.display.flip()

    def _draw_board(self):
        for position in self.problem.floor:
            rect = self._tile_rect(position)

            pygame.draw.rect(
                self.screen,
                (235, 235, 235),
                rect
            )

            pygame.draw.rect(
                self.screen,
                (195, 195, 195),
                rect,
                1
            )

        for position in self.problem.walls:
            rect = self._tile_rect(position)

            pygame.draw.rect(
                self.screen,
                (45, 45, 45),
                rect
            )

    def _draw_goals(self):
        for position in self.problem.goals:
            rect = self._tile_rect(position)

            pygame.draw.circle(
                self.screen,
                (220, 180, 40),
                rect.center,
                max(
                    5,
                    self.tile_size // 6
                )
            )

    def _draw_boxes(
        self,
        boxes,
        box_owner
    ):
        for position in boxes:
            rect = self._tile_rect(position)

            owner = box_owner.get(position)

            if owner == 1:
                color = (
                    60,
                    110,
                    200
                )
            elif owner == 2:
                color = (
                    200,
                    70,
                    70
                )
            else:
                color = (
                    145,
                    145,
                    145
                )

            box_rect = rect.inflate(
                -self.tile_size // 6,
                -self.tile_size // 6
            )

            pygame.draw.rect(
                self.screen,
                color,
                box_rect,
                border_radius=6
            )

            if position in self.problem.goals:
                pygame.draw.rect(
                    self.screen,
                    (240, 200, 50),
                    box_rect,
                    3,
                    border_radius=6
                )

    def _draw_agent(
        self,
        position,
        color,
        label
    ):
        rect = self._tile_rect(position)

        pygame.draw.circle(
            self.screen,
            color,
            rect.center,
            max(
                8,
                self.tile_size // 3
            )
        )

        text = self.small_font.render(
            label,
            True,
            (255, 255, 255)
        )

        text_rect = text.get_rect(
            center=rect.center
        )

        self.screen.blit(
            text,
            text_rect
        )

    def _draw_info(
        self,
        box_owner,
        step_count,
        max_steps
    ):
        score1 = sum(
            1
            for owner in box_owner.values()
            if owner == 1
        )

        score2 = sum(
            1
            for owner in box_owner.values()
            if owner == 2
        )

        y = (
            self.margin
            + self.rows * self.tile_size
            + 10
        )

        score_text = (
            f"Agent 1: {score1}    "
            f"Agent 2: {score2}"
        )

        score_surface = self.font.render(
            score_text,
            True,
            (30, 30, 30)
        )

        self.screen.blit(
            score_surface,
            (self.margin, y)
        )

        step_text = (
            f"Step: {step_count}/{max_steps}"
        )

        step_surface = self.small_font.render(
            step_text,
            True,
            (80, 80, 80)
        )

        self.screen.blit(
            step_surface,
            (
                self.margin,
                y + 32
            )
        )

    def draw_game_over(
        self,
        state,
        step_count,
        max_steps
    ):
        self.draw(
            state,
            step_count,
            max_steps
        )

        _, _, _, box_owner = state

        score1 = sum(
            1
            for owner in box_owner.values()
            if owner == 1
        )

        score2 = sum(
            1
            for owner in box_owner.values()
            if owner == 2
        )

        if score1 > score2:
            result = "Agent 1 wins"
        elif score2 > score1:
            result = "Agent 2 wins"
        else:
            result = "Draw"

        overlay = pygame.Surface(
            (
                self.width,
                self.height
            ),
            pygame.SRCALPHA
        )

        overlay.fill(
            (0, 0, 0, 120)
        )

        self.screen.blit(
            overlay,
            (0, 0)
        )

        title = self.font.render(
            result,
            True,
            (255, 255, 255)
        )

        score = self.small_font.render(
            f"Score: {score1} - {score2}",
            True,
            (255, 255, 255)
        )

        title_rect = title.get_rect(
            center=(
                self.width // 2,
                self.height // 2 - 20
            )
        )

        score_rect = score.get_rect(
            center=(
                self.width // 2,
                self.height // 2 + 20
            )
        )

        self.screen.blit(
            title,
            title_rect
        )

        self.screen.blit(
            score,
            score_rect
        )

        pygame.display.flip()