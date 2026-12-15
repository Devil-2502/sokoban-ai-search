import time
class GameEngine:
    def __init__(
        self,
        problem,
        agent1_controller,
        agent2_controller,
        max_steps
    ):
        self.problem = problem
        self.agent1_controller = agent1_controller
        self.agent2_controller = agent2_controller
        self.max_steps = max_steps

        self.state = problem.initial_state
        self.step_count = 0
        self.finished = False

        self.agent1_time = 0.0
        self.agent2_time = 0.0

    def reset(self):
        self.state = self.problem.initial_state
        self.step_count = 0
        self.finished = False

        self.agent1_time = 0.0
        self.agent2_time = 0.0

    def get_state(self):
        return self.state

    def get_step_count(self):
        return self.step_count

    def get_score(self):
        return self.problem.score(self.state)

    def is_finished(self):
        return (
            self.finished
            or self.step_count >= self.max_steps
        )

    def step(self):
        if self.is_finished():
            return self.state

        start_time = time.time()

        action1 = self.agent1_controller.get_action(
            self.state,
            self.problem
        )

        self.agent1_time = time.time() - start_time

        start_time = time.time()

        action2 = self.agent2_controller.get_action(
            self.state,
            self.problem
        )

        self.agent2_time = time.time() - start_time

        if self.agent1_time > 1.0:
            print(
                f"Warning: Agent 1 decision time = "
                f"{self.agent1_time:.3f}s"
            )

        if self.agent2_time > 1.0:
            print(
                f"Warning: Agent 2 decision time = "
                f"{self.agent2_time:.3f}s"
            )

        self.state = self.problem.result(
            self.state,
            (action1, action2)
        )

        self.step_count += 1

        if self.step_count >= self.max_steps:
            self.finished = True

        return self.state

    def run(self):
        while not self.is_finished():
            self.step()

        return self.state