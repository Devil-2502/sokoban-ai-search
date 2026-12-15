import os
import sys
import pygame

CURRENT_DIR = os.path.dirname(
    os.path.abspath(__file__)
)

ENGINE_DIR = os.path.join(
    CURRENT_DIR,
    "engine"
)

AGENT_DIR = os.path.join(
    CURRENT_DIR,
    "agents"
)

sys.path.insert(0, ENGINE_DIR)
sys.path.insert(0, AGENT_DIR)

from CompetitiveProblem import CompetitiveProblem
from GameEngine import GameEngine
from Renderer import Renderer

from agent1_controller import (
    get_agent_instance as get_agent1
)

from agent2_controller import (
    get_agent_instance as get_agent2
)

def find_map():
    map_dir = os.path.join(
        CURRENT_DIR,
        "maps"
    )

    if not os.path.exists(map_dir):
        return None

    map_files = [
        file
        for file in os.listdir(map_dir)
        if file.endswith(".txt")
    ]

    if not map_files:
        return None

    preferred = os.path.join(
        map_dir,
        "example_map_2agent.txt"
    )

    if os.path.exists(preferred):
        return preferred

    return os.path.join(
        map_dir,
        map_files[0]
    )

def get_number_of_steps():
    while True:
        value = input(
            "Nhap so buoc n: "
        ).strip()

        try:
            steps = int(value)

            if steps > 0:
                return steps

            print(
                "So buoc phai lon hon 0."
            )

        except ValueError:
            print(
                "Vui long nhap mot so nguyen."
            )


def main():
    map_path = find_map()

    if map_path is None:
        print(
            "Khong tim thay map trong "
            "Task1_Competitive/maps/"
        )
        return

    max_steps = get_number_of_steps()

    pygame.init()

    problem = CompetitiveProblem(
        map_path
    )

    agent1 = get_agent1()
    agent2 = get_agent2()

    engine = GameEngine(
        problem,
        agent1,
        agent2,
        max_steps
    )

    renderer = Renderer(
        problem
    )

    clock = pygame.time.Clock()

    running = True
    finished = False

    renderer.draw(
        engine.get_state(),
        engine.get_step_count(),
        max_steps
    )

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            elif (
                event.type == pygame.KEYDOWN
                and event.key == pygame.K_ESCAPE
            ):
                running = False

        if not running:
            break

        if not finished:
            engine.step()

            renderer.draw(
                engine.get_state(),
                engine.get_step_count(),
                max_steps
            )

            if engine.is_finished():
                finished = True
        else:
            renderer.draw_game_over(
                engine.get_state(),
                engine.get_step_count(),
                max_steps
            )

        clock.tick(2)

    pygame.quit()

if __name__ == "__main__":
    main()