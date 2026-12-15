import os
import pygame

from Problem import SokobanProblem
from SearchAlgorithms import SearchAlgorithms
from heuristics import make_heuristic


class SokobanGUI:
    def __init__(self, map_path):
        pygame.init()

        self.problem = SokobanProblem(map_path)

        self.screen_width = 900
        self.screen_height = 700

        self.screen = pygame.display.set_mode(
            (self.screen_width, self.screen_height)
        )
        pygame.display.set_caption("Sokoban - Single Agent")

        self.clock = pygame.time.Clock()

        self.font = pygame.font.SysFont("arial", 22)
        self.small_font = pygame.font.SysFont("arial", 18)

        self.running = True
        self.paused = False

        self.algorithm = "UCS"

        self.solution_node = None
        self.actions = []
        self.states = []

        self.current_step = 0
        self.status = "Ready"

        self.playback_delay = 300
        self.last_playback_time = pygame.time.get_ticks()

        self.tile_size = self._calculate_tile_size()

    def _calculate_tile_size(self):
        positions = (
            self.problem.walls
            | self.problem.floor
            | self.problem.goals
        )

        if not positions:
            return 40

        rows = max(
            position[0]
            for position in positions
        ) + 1

        cols = max(
            position[1]
            for position in positions
        ) + 1

        available_width = 650
        available_height = 580

        tile_width = available_width // cols
        tile_height = available_height // rows

        return max(
            25,
            min(tile_width, tile_height)
        )

    def _board_offset(self):
        positions = (
            self.problem.walls
            | self.problem.floor
            | self.problem.goals
        )

        max_row = max(
            position[0]
            for position in positions
        )

        max_col = max(
            position[1]
            for position in positions
        )

        board_width = (
            (max_col + 1)
            * self.tile_size
        )

        board_height = (
            (max_row + 1)
            * self.tile_size
        )

        offset_x = (
            40
            + (650 - board_width) // 2
        )

        offset_y = (
            50
            + (580 - board_height) // 2
        )

        return offset_x, offset_y

    def _tile_rect(self, position):
        row, col = position

        offset_x, offset_y = self._board_offset()

        return pygame.Rect(
            offset_x + col * self.tile_size,
            offset_y + row * self.tile_size,
            self.tile_size,
            self.tile_size
        )

    def solve(self):
        self.status = "Searching..."

        if self.algorithm == "UCS":
            node, expanded, frontier = (
                SearchAlgorithms.ucs(
                    self.problem
                )
            )
        else:
            heuristic = make_heuristic(
                self.problem
            )

            node, expanded, frontier = (
                SearchAlgorithms.a_star(
                    self.problem,
                    heuristic
                )
            )

        self.solution_node = node

        if node is None:
            self.actions = []
            self.states = [
                self.problem.initial_state
            ]
            self.current_step = 0
            self.status = "No solution"
            return

        self.actions = node.get_path_actions()
        self.states = node.get_path_states()

        self.current_step = 0
        self.paused = False
        self.last_playback_time = pygame.time.get_ticks()

        self.status = (
            f"Solved - Expanded: {expanded}"
        )

    def reset(self):
        self.solution_node = None
        self.actions = []
        self.states = []

        self.current_step = 0
        self.paused = False
        self.last_playback_time = pygame.time.get_ticks()

        self.status = "Ready"

    def current_state(self):
        if not self.states:
            return self.problem.initial_state

        index = max(
            0,
            min(
                self.current_step,
                len(self.states) - 1
            )
        )

        return self.states[index]

    def next_step(self):
        if not self.states:
            return

        if self.current_step < len(self.states) - 1:
            self.current_step += 1
            self.last_playback_time = pygame.time.get_ticks()

    def previous_step(self):
        if not self.states:
            return

        if self.current_step > 0:
            self.current_step -= 1
            self.last_playback_time = pygame.time.get_ticks()

    def update_playback(self):
        if self.paused or not self.states:
            return

        if self.current_step >= len(self.states) - 1:
            return

        now = pygame.time.get_ticks()

        if now - self.last_playback_time >= self.playback_delay:
            self.current_step += 1
            self.last_playback_time = now

            if self.current_step >= len(self.states) - 1:
                self.status = "Playback complete"

    def handle_event(self, event):
        if event.type != pygame.KEYDOWN:
            return

        if event.key == pygame.K_ESCAPE:
            self.running = False

        elif event.key == pygame.K_SPACE:
            self.paused = not self.paused
            self.last_playback_time = pygame.time.get_ticks()

        elif event.key == pygame.K_RIGHT:
            self.next_step()

        elif event.key == pygame.K_LEFT:
            self.previous_step()

        elif event.key == pygame.K_r:
            self.reset()

        elif event.key == pygame.K_u:
            self.algorithm = "UCS"
            self.reset()

        elif event.key == pygame.K_a:
            self.algorithm = "A*"
            self.reset()

        elif event.key == pygame.K_RETURN:
            self.solve()

    def draw(self):
        self.screen.fill(
            (245, 245, 245)
        )

        state = self.current_state()
        agent_pos, box_positions = state

        self._draw_board()
        self._draw_goals()
        self._draw_boxes(box_positions)
        self._draw_agent(agent_pos)
        self._draw_info()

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
                (190, 190, 190),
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
                (210, 170, 40),
                rect.center,
                max(
                    5,
                    self.tile_size // 6
                )
            )

    def _draw_boxes(self, boxes):
        for position in boxes:
            rect = self._tile_rect(position)

            box_rect = rect.inflate(
                -self.tile_size // 6,
                -self.tile_size // 6
            )

            pygame.draw.rect(
                self.screen,
                (150, 105, 55),
                box_rect,
                border_radius=5
            )

            if position in self.problem.goals:
                pygame.draw.rect(
                    self.screen,
                    (240, 200, 50),
                    box_rect,
                    3,
                    border_radius=5
                )

    def _draw_agent(self, position):
        rect = self._tile_rect(position)

        pygame.draw.circle(
            self.screen,
            (60, 110, 200),
            rect.center,
            max(
                8,
                self.tile_size // 3
            )
        )

        text = self.small_font.render(
            "A",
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

    def _draw_info(self):
        x = 710
        y = 40

        title = self.font.render(
            "SOKOBAN",
            True,
            (30, 30, 30)
        )

        self.screen.blit(
            title,
            (x, y)
        )

        algorithm_surface = self.small_font.render(
            f"Algorithm: {self.algorithm}",
            True,
            (50, 50, 50)
        )

        self.screen.blit(
            algorithm_surface,
            (x, y + 50)
        )

        action_surface = self.small_font.render(
            f"Actions: {len(self.actions)}",
            True,
            (50, 50, 50)
        )

        self.screen.blit(
            action_surface,
            (x, y + 80)
        )

        step_surface = self.small_font.render(
            f"Step: {self.current_step}/"
            f"{max(0, len(self.states) - 1)}",
            True,
            (50, 50, 50)
        )

        self.screen.blit(
            step_surface,
            (x, y + 110)
        )

        if self.actions and self.current_step > 0:
            action = self.actions[
                self.current_step - 1
            ]
        else:
            action = "-"

        action_surface = self.small_font.render(
            f"Last action: {action}",
            True,
            (50, 50, 50)
        )

        self.screen.blit(
            action_surface,
            (x, y + 140)
        )

        status_surface = self.small_font.render(
            self.status,
            True,
            (50, 50, 50)
        )

        self.screen.blit(
            status_surface,
            (x, y + 180)
        )

        if self.paused:
            playback_text = "PAUSED"
        else:
            playback_text = "PLAYBACK"

        playback_surface = self.small_font.render(
            playback_text,
            True,
            (50, 50, 50)
        )

        self.screen.blit(
            playback_surface,
            (x, y + 210)
        )

        controls = [
            "ENTER: Solve",
            "U: UCS",
            "A: A*",
            "SPACE: Pause",
            "LEFT: Backward",
            "RIGHT: Forward",
            "R: Reset",
            "ESC: Exit"
        ]

        for index, text in enumerate(controls):
            surface = self.small_font.render(
                text,
                True,
                (80, 80, 80)
            )

            self.screen.blit(
                surface,
                (
                    x,
                    y + 250 + index * 27
                )
            )

    def run(self):
        while self.running:
            for event in pygame.event.get():
                self.handle_event(event)

            self.update_playback()
            self.draw()

            self.clock.tick(30)

        pygame.quit()


def find_default_map():
    current_dir = os.path.dirname(
        os.path.abspath(__file__)
    )

    map_dir = os.path.join(
        current_dir,
        "maps"
    )

    preferred = os.path.join(
        map_dir,
        "example_map.txt"
    )

    if os.path.exists(preferred):
        return preferred

    if os.path.exists(map_dir):
        files = [
            file
            for file in os.listdir(map_dir)
            if file.endswith(".txt")
        ]

        if files:
            return os.path.join(
                map_dir,
                files[0]
            )

    return None


def main():
    map_path = find_default_map()

    if map_path is None:
        print(
            "Không tìm thấy map trong thư mục mặc định. "
        )
        return

    app = SokobanGUI(map_path)
    app.run()

if __name__ == "__main__":
    main()