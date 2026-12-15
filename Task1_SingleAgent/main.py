import os
import sys
from Problem import SokobanProblem
from SearchAlgorithms import SearchAlgorithms
from heuristics import make_heuristic

def solve(map_path, algorithm):
    problem = SokobanProblem(map_path)
    if algorithm == "ucs":
        goal_node, nodes_expanded, max_frontier = SearchAlgorithms.ucs(problem)
    elif algorithm == "astar":
        heuristic = make_heuristic(problem)
        goal_node, nodes_expanded, max_frontier = SearchAlgorithms.a_star(problem, heuristic)
    else:
        raise ValueError(f"Thuật toán không hợp lệ: {algorithm} (chỉ nhận 'ucs' hoặc 'astar')")
    return goal_node, nodes_expanded, max_frontier

def print_result(algorithm, goal_node, nodes_expanded, max_frontier):
    print(f"--- {algorithm.upper()} ---")
    if goal_node is None:
        print("Không tìm thấy lời giải.")
        return
    print("Actions:", goal_node.get_path_actions())
    print("Total cost:", goal_node.path_cost)
    print("Nodes expanded:", nodes_expanded)
    print("Max frontier size:", max_frontier)
    print()

if __name__ == "__main__":
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    if len(sys.argv) > 1:
        map_path = sys.argv[1]
    else:
        map_path = os.path.join(BASE_DIR, "maps", "example_map.txt")

    for algo in ("ucs", "astar"):
        goal_node, nodes_expanded, max_frontier = solve(map_path, algo)
        print_result(algo, goal_node, nodes_expanded, max_frontier)