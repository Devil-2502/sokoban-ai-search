import os
from collections import deque
from Problem import SokobanProblem
from heuristics import make_heuristic

def test_heuristic_consistency():

    base_dir = os.path.dirname(os.path.abspath(__file__))
    map_path = os.path.join(base_dir, "maps", "map_1box.txt")
    
    if not os.path.exists(map_path):
        print(f"Map {map_path} không tồn tại.")
        return
        
    problem = SokobanProblem(map_path)
    heuristic = make_heuristic(problem)

    print(f"Đang thu thập các trạng thái có thể tiếp cận từ {map_path} để kiểm tra tính nhất quán...\n")
    explored_states = set()
    queue = deque([problem.initial_state])
    explored_states.add(problem.initial_state)
    while queue and len(explored_states) < 100:
        current_state = queue.popleft()
        
        for action in problem.actions(current_state):
            next_state = problem.result(current_state, action)
            if next_state not in explored_states:
                explored_states.add(next_state)
                queue.append(next_state)
                
    print(f"{'Trạng thái n':<25} | {'Hành động':<6} | {'h(n)':<5} | {'c':<3} | {'h(n_prime)':<10} | {'Nhất quán?':<12}")
    print("-" * 75)
    
    all_consistent = True
    display_count = 0
    
    for state in explored_states:
        h_n = heuristic(state)

        if problem.goal_test(state):
            if h_n != 0:
                print(f"Vi phạm điều kiện 1: Trạng thái đích có h(n) = {h_n} != 0. Không nhất quán!")
                all_consistent = False

        for action in problem.actions(state):
            next_state = problem.result(state, action)
            c = problem.step_cost(state, action, next_state)
            h_n_prime = heuristic(next_state)
            
            is_consistent = h_n <= c + h_n_prime
            if not is_consistent:
                all_consistent = False

            if display_count < 20 or not is_consistent:
                s_str = str(state)
                
                if len(s_str) > 22:
                    s_str = s_str[:19] + "..."
                print(f"{s_str:<25} | {action:<6} | {h_n:<5} | {c:<3} | {h_n_prime:<10} | {str(is_consistent):<12}")
                display_count += 1

    if all_consistent:
        print(f"\nĐã kiểm tra {len(explored_states)} trạng thái.")
        print("Kết luận: Heuristic CÓ TÍNH NHẤT QUÁN (đơn điệu) trên các trạng thái đã kiểm tra.")
    else:
        print("\nKết luận: Heuristic KHÔNG CÓ TÍNH NHẤT QUÁN.")

if __name__ == '__main__':
    test_heuristic_consistency()