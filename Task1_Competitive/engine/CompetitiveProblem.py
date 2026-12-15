class CompetitiveProblem:
    DELTA = {
        "North": (-1, 0),
        "South": (1, 0),
        "West": (0, -1),
        "East": (0, 1),
        "Stay": (0, 0),
    }

    def __init__(self, map_path):
        self.walls, self.floor, self.goals, agent1_pos, agent2_pos, box_positions = self._parse_map(map_path)
        box_owner = {g: None for g in self.goals} 
        self.initial_state = (agent1_pos, agent2_pos, frozenset(box_positions), box_owner)

    def _parse_map(self, map_path):
        walls, floor, goals = set(), set(), set()
        agent1_pos = None          
        agent2_pos = None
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
                if ch == "1":
                    agent1_pos = pos
                if ch == "2":
                    agent2_pos = pos
                if ch in (" ", "1", "2", "B", "C", "D"):
                    floor.add(pos)
        assert agent1_pos is not None, "Map lỗi: không tìm thấy agent 1"
        assert agent2_pos is not None, "Map lỗi: không tìm thấy agent 2"
        return walls, floor, goals, agent1_pos, agent2_pos, box_positions

    def _compute_move(self, pos, box_positions, action):
        dr, dc = self.DELTA[action]
        if (dr, dc) == (0, 0):
            return pos, None   
        new_pos = (pos[0] + dr, pos[1] + dc)
        if new_pos not in self.floor:
            return pos, None    
        if new_pos in box_positions:
            new_box_pos = (new_pos[0] + dr, new_pos[1] + dc)
            if new_box_pos not in self.floor or new_box_pos in box_positions:
                return pos, None                     
            return new_pos, (new_pos, new_box_pos)
        return new_pos, None   

    def result(self, state, joint_action):
        pos1, pos2, box_positions, box_owner = state
        a1, a2 = joint_action

        new_pos1, push1 = self._compute_move(pos1, box_positions, a1)
        new_pos2, push2 = self._compute_move(pos2, box_positions, a2)

        if new_pos1 == new_pos2 or (new_pos1 == pos2 and new_pos2 == pos1):
            new_pos1, new_pos2 = pos1, pos2
            push1, push2 = None, None
        if push1 is not None and push2 is not None and push1[1] == push2[1]:
            new_pos1, new_pos2 = pos1, pos2
            push1, push2 = None, None
        new_boxes = set(box_positions)
        new_owner = dict(box_owner)
        for push, agent_id in ((push1, 1), (push2, 2)):
            if push:
                old_box_pos, new_box_pos = push
                new_boxes.discard(old_box_pos)
                new_boxes.add(new_box_pos)
                if old_box_pos in new_owner:
                    new_owner[old_box_pos] = None       
                if new_box_pos in self.goals:
                    new_owner[new_box_pos] = agent_id     
        return (new_pos1, new_pos2, frozenset(new_boxes), new_owner)

    def score(self, state):
        _, _, _, box_owner = state
        score1 = sum(1 for owner in box_owner.values() if owner == 1)
        score2 = sum(1 for owner in box_owner.values() if owner == 2)
        return score1, score2