import time
import heapq

class Agent2Controller:
    def __init__(self, agent_id=2):
        self.agent_id = agent_id

    def get_action(self, state, problem):

        start_time = time.time()
        
        my_pos = state[0] if self.agent_id == 1 else state[1]
        other_pos = state[1] if self.agent_id == 1 else state[0]
        boxes = state[2]
        box_owners = state[3]
        
        my_goals = set(problem.goals)

        def heuristic(curr_pos, curr_boxes):
            unowned_boxes = [b for b in curr_boxes if box_owners.get(b) != self.agent_id]
            if not unowned_boxes:
                return 0
            
            # Find nearest unowned box
            dist_to_box = min(abs(curr_pos[0] - b[0]) + abs(curr_pos[1] - b[1]) for b in unowned_boxes)
            return dist_to_box

        initial_search_state = (my_pos, tuple(sorted(boxes)))

        counter = 0
        queue = []
        heapq.heappush(queue, (0, counter, initial_search_state, []))
        
        visited = set([initial_search_state])
        
        initial_score = sum(1 for g in my_goals if g in set(boxes) and box_owners.get(g) == self.agent_id)
        
        while queue:
            if time.time() - start_time > 0.95:
                break
                
            f_score, _, (curr_pos, curr_boxes), path = heapq.heappop(queue)
            curr_boxes_set = set(curr_boxes)

            current_score = sum(1 for g in my_goals if g in curr_boxes_set)

            if any(b in my_goals and b not in set(boxes) for b in curr_boxes_set) and len(path) > 0:
                return path[0]
                
            # Expand
            for action_name, (dr, dc) in problem.DELTA.items():
                if action_name == "Stay":
                    continue
                    
                next_pos = (curr_pos[0] + dr, curr_pos[1] + dc)
                
                if next_pos not in problem.floor or next_pos == other_pos:
                    continue
                    
                next_boxes = set(curr_boxes)
                
                if next_pos in next_boxes:
                    push_pos = (next_pos[0] + dr, next_pos[1] + dc)
                    if push_pos not in problem.floor or push_pos == other_pos or push_pos in next_boxes:
                        continue
                    next_boxes.remove(next_pos)
                    next_boxes.add(push_pos)
                    
                next_search_state = (next_pos, tuple(sorted(next_boxes)))
                
                if next_search_state not in visited:
                    visited.add(next_search_state)
                    counter += 1
                    g_score = len(path) + 1
                    h_score = heuristic(next_pos, next_boxes)
                    heapq.heappush(queue, (g_score + h_score, counter, next_search_state, path + [action_name]))
                    
        return "Stay"

def get_agent_instance():
    return Agent2Controller(agent_id=2)