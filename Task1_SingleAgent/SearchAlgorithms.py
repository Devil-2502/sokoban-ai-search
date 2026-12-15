import heapq
import itertools
from Node import Node

class SearchAlgorithms:
    @staticmethod
    def graph_search(problem, heuristic=None):
        if heuristic is None:
            heuristic = lambda state: 0
        counter = itertools.count()    
        frontier = []
        start_node = Node(problem.initial_state)
        priority = start_node.path_cost + heuristic(start_node.state)
        heapq.heappush(frontier, (priority, next(counter), start_node))
        explored = set()
        nodes_expanded = 0
        max_frontier_size = 0

        while frontier:
            max_frontier_size = max(max_frontier_size, len(frontier))
            priority, _, node = heapq.heappop(frontier)
            if node.state in explored:
                continue
            explored.add(node.state)
            nodes_expanded += 1
            if problem.goal_test(node.state):
                return node, nodes_expanded, max_frontier_size
            for action in problem.actions(node.state):
                child_state = problem.result(node.state, action)
                if child_state in explored:
                    continue
                child_cost = node.path_cost + problem.step_cost(node.state, action, child_state)
                child_node = Node(child_state, parent = node, action = action, path_cost = child_cost)
                priority = child_cost + heuristic(child_state)
                heapq.heappush(frontier, (priority, next(counter), child_node))
        return None, nodes_expanded, max_frontier_size

    @staticmethod
    def ucs(problem):
        return SearchAlgorithms.graph_search(problem, heuristic=None)

    @staticmethod
    def a_star(problem, heuristic):
        return SearchAlgorithms.graph_search(problem, heuristic=heuristic)


if __name__ == "__main__":
    import os
    from Problem import SokobanProblem
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    map_path = os.path.join(BASE_DIR, "maps", "example_map.txt")
    problem = SokobanProblem(map_path)
    def dummy_heuristic(state):
        agent_pos, box_positions = state
        return len(box_positions - problem.goals)  
    goal_ucs, nodes_ucs, frontier_ucs = SearchAlgorithms.ucs(problem)
    goal_astar, nodes_astar, frontier_astar = SearchAlgorithms.a_star(problem, dummy_heuristic)
    print("UCS  -> cost:", goal_ucs.path_cost, "| nodes_expanded:", nodes_ucs, "| max_frontier:", frontier_ucs)
    print("A*   -> cost:", goal_astar.path_cost, "| nodes_expanded:", nodes_astar, "| max_frontier:", frontier_astar)
    print("Actions (UCS):", goal_ucs.get_path_actions())