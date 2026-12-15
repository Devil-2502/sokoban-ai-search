class SokobanProblem:
    DELTA = {
        "North": (-1, 0),
        "South": (1, 0),
        "West": (0, -1),
        "East": (0, 1),
    }

    def __init__(self, map_path):
        self.walls, self.floor, self.goals, agent_pos, box_positions = self._parse_map(map_path)
        self.initial_state = (agent_pos, frozenset(box_positions))
        self.num_boxes = len(box_positions)        
        assert len(box_positions) == len(self.goals), "Map lỗi: số hộp và số đích không khớp"

    def _parse_map(self, map_path):
        walls, floor, goals = set(), set(), set()
        agent_pos = None
        box_positions = set()

        with open(map_path, "r", encoding="utf-8") as f:
            lines = [line.rstrip("\n") for line in f]

        for r, line in enumerate(lines):
            for c, ch in enumerate(line):
                pos = (r, c)
                if ch == "%":
                    walls.add(pos)
                    continue
                if ch in ("D", "C"):
                    goals.add(pos)
                if ch in ("B", "C"):
                    box_positions.add(pos)
                if ch == "A":
                    agent_pos = pos
                if ch in (" ", "A", "B", "C", "D"):
                    floor.add(pos)

        assert agent_pos is not None, "Map lỗi: không tìm thấy agent (A)"
        return walls, floor, goals, agent_pos, box_positions

    def actions(self, state):
        agent_pos, box_positions = state
        valid = []
        for action, (dr, dc) in self.DELTA.items():
            if self._is_valid_action(agent_pos, box_positions, dr, dc):
                valid.append(action)
        return valid

    def _is_valid_action(self, agent_pos, box_positions, dr, dc):
        new_pos = (agent_pos[0] + dr, agent_pos[1] + dc)
        # Tường hoặc ngoài map
        if new_pos not in self.floor:
            return False
        # Có hộp -> ô phía sau hộp phải trống
        if new_pos in box_positions:
            new_box_pos = (new_pos[0] + dr, new_pos[1] + dc)
            if new_box_pos not in self.floor or new_box_pos in box_positions:
                return False
        return True

    def result(self, state, action):
        agent_pos, box_positions = state
        dr, dc = self.DELTA[action]
        new_pos = (agent_pos[0] + dr, agent_pos[1] + dc)

        if new_pos in box_positions:
            # Đẩy hộp: bỏ vị trí cũ, thêm vị trí mới; frozenset để state hashable
            new_boxes = set(box_positions)
            new_boxes.remove(new_pos)
            new_boxes.add((new_pos[0] + dr, new_pos[1] + dc))
            new_box_positions = frozenset(new_boxes)
        else:
            new_box_positions = box_positions   # không đẩy hộp nào, giữ nguyên

        return (new_pos, new_box_positions)

    def goal_test(self, state):
        agent_pos, box_positions = state
        return box_positions == self.goals

    def step_cost(self, state, action, next_state):
        return 1

    def with_initial_state(self, new_initial_state):
        "Tạo bản sao problem nhưng đổi initial_state — Khoa dùng ở test_admissibility.py (Req 4)."
        import copy
        new_problem = copy.copy(self)
        new_problem.initial_state = new_initial_state
        return new_problem


if __name__ == "__main__":
    import os
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    map_path = os.path.join(BASE_DIR, "maps", "example_map.txt")

    p = SokobanProblem(map_path)
    print(p.initial_state)
    print(p.goals)
    print(p.actions(p.initial_state))