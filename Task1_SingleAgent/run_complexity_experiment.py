import os
import time
import csv
from Problem import SokobanProblem
from SearchAlgorithms import SearchAlgorithms
from heuristics import make_heuristic

def run_experiments():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    maps_dir = os.path.join(base_dir, "maps")
    map_files = [
        "map_1box.txt",
        "map_2box.txt",
        "map_3box.txt",
        "map_4box.txt",
        "map_5box.txt"
    ]

    results_file = os.path.join(base_dir, "experiment_results.csv")
    with open(results_file, "w", newline="", encoding="utf-8") as csv_file:
        writer = csv.writer(csv_file)

        writer.writerow([
            "Map",
            "Algorithm",
            "Time (s)",
            "Nodes Expanded",
            "Max Frontier",
            "Cost"
        ])

        print("================================================================================")
        print("COMPLEXITY EXPERIMENT: UCS vs A*")
        print("================================================================================")
        print(f"{'Map':<15} | {'Algorithm':<5} | {'Time (s)':<10} | {'Nodes Expanded':<15} | {'Max Frontier':<15} | {'Cost':<5}")
        print("-" * 80)

        for map_file in map_files:
            map_path = os.path.join(maps_dir, map_file)
            if not os.path.exists(map_path):
                print(f"WARNING: Không tìm thấy map: {map_file}")
                continue
# UCS
            problem = SokobanProblem(map_path)
            start_time = time.time()
            goal_node_ucs, expanded_ucs, max_frontier_ucs = SearchAlgorithms.ucs(problem)
            ucs_time = time.time() - start_time
            ucs_cost = goal_node_ucs.path_cost if goal_node_ucs else -1
            print(f"{map_file:<15} | {'UCS':<5} | {ucs_time:<10.4f} | {expanded_ucs:<15} | {max_frontier_ucs:<15} | {ucs_cost:<5}")
            writer.writerow([
                map_file,
                "UCS",
                f"{ucs_time:.4f}",
                expanded_ucs,
                max_frontier_ucs,
                ucs_cost
            ])
# A*
            heuristic = make_heuristic(problem)
            start_time = time.time()
            goal_node_astar, expanded_astar, max_frontier_astar = SearchAlgorithms.a_star(
                problem, heuristic
            )
            astar_time = time.time() - start_time
            astar_cost = goal_node_astar.path_cost if goal_node_astar else -1
            print(f"{map_file:<15} | {'A*':<5} | {astar_time:<10.4f} | {expanded_astar:<15} | {max_frontier_astar:<15} | {astar_cost:<5}")
            writer.writerow([
                map_file,
                "A*",
                f"{astar_time:.4f}",
                expanded_astar,
                max_frontier_astar,
                astar_cost
            ])
            print("-" * 80)
    print(f"\nKết quả đã được lưu vào: {results_file}")

if __name__ == '__main__':
    run_experiments()