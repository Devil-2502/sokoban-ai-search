import os
from collections import deque
from Problem import SokobanProblem
from SearchAlgorithms import SearchAlgorithms
from heuristics import make_heuristic

def test_heuristic_admissibility():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    map_path = os.path.join(base_dir, "maps", "map_1box.txt")
    if not os.path.exists(map_path):
        print(f"Map {map_path} không tồn tại.")
        return 
    problem = SokobanProblem(map_path)
    heuristic = make_heuristic(problem)
    print(f"Đang thu thập các trạng thái có thể tiếp cận từ {map_path} để kiểm tra tính chấp nhận được của heuristic...")
    states_to_test = []
    queue = deque([problem.initial_state])
    explored = set([problem.initial_state])
    
    while queue and len(states_to_test) < 20:
        current_state = queue.popleft()
        states_to_test.append(current_state)
        for action in problem.actions(current_state):
            next_state = problem.result(current_state, action)
            if next_state not in explored:
                explored.add(next_state)
                queue.append(next_state)
  
    print(f"\nĐã thu thập {len(states_to_test)} trạng thái. Đang chạy UCS để tìm h*(n) cho từng trạng thái...\n")
    print(f"{'Trạng thái':<35} | {'h(n)':<10} | {'h*(n)':<10} | {'Chấp nhận?':<12}")
    print("-" * 75)
    all_admissible = True
    for state in states_to_test:
        sub_problem = problem.with_initial_state(state)
        sub_goal, _, _ = SearchAlgorithms.ucs(sub_problem)
        h_star = sub_goal.path_cost if sub_goal else float('inf')
        h_n = heuristic(state)
        is_admissible = h_n <= h_star
        if not is_admissible:
            all_admissible = False 
        state_str = str(state)
        if len(state_str) > 32:
            state_str = state_str[:29] + "..."     
        print(f"{state_str:<35} | {h_n:<10} | {h_star:<10} | {str(is_admissible):<12}")     
    if all_admissible:
        print("\nKết luận: Heuristic có tính chấp nhận được trên các trạng thái đã kiểm tra (h(n) <= h*(n)).")
    else:
        print("\nKết luận: Heuristic KHÔNG có tính chấp nhận được.")

if __name__ == '__main__':
    test_heuristic_admissibility()