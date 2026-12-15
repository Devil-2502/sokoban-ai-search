from collections import deque
from Problem import SokobanProblem


def _bfs_from(start, floor):
    dist = {start: 0}
    queue = deque([start])
    while queue:
        cur = queue.popleft()
        for (dr, dc) in SokobanProblem.DELTA.values():
            neighbor = (cur[0] + dr, cur[1] + dc)
            if neighbor in floor and neighbor not in dist:
                dist[neighbor] = dist[cur] + 1
                queue.append(neighbor)
    return dist

def build_distance_maps(problem):
    return {goal: _bfs_from(goal, problem.floor) for goal in problem.goals}

def make_heuristic(problem):
    distance_maps = build_distance_maps(problem)
    def heuristic(state):
        agent_pos, box_positions = state
        total = 0
        for box in box_positions:
            total += min(distance_maps[goal].get(box, float("inf")) for goal in problem.goals)
        return total
    return heuristic

if __name__ == "__main__":
    import os
    from SearchAlgorithms import SearchAlgorithms
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    map_path = os.path.join(BASE_DIR, "maps", "example_map.txt")
    problem = SokobanProblem(map_path)
    h = make_heuristic(problem)
    print("h(initial_state) =", h(problem.initial_state))
    goal_node, nodes_expanded, max_frontier = SearchAlgorithms.a_star(problem, h)
    print("A* (heuristic thật) -> cost:", goal_node.path_cost,
          "| nodes_expanded:", nodes_expanded, "| max_frontier:", max_frontier)