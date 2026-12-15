import time
from collections import deque

class Agent1Controller:
    def __init__(self, agent_id=1):
        self.agent_id = agent_id

    def get_action(self, state, problem):

        start_time = time.time()
        
        my_pos = state[0] if self.agent_id == 1 else state[1]
        other_pos = state[1] if self.agent_id == 1 else state[0]
        boxes = state[2]
        box_owners = state[3]
        
        my_goals = set(problem.goals)
        
        initial_search_state = (my_pos, tuple(sorted(boxes)))
        queue = deque([(initial_search_state, [])])
        visited = set([initial_search_state])
        
        while queue:
            if time.time() - start_time > 0.95:
                break
                
            (curr_pos, curr_boxes), path = queue.popleft()
            curr_boxes_set = set(curr_boxes)
            
            current_score = sum(1 for g in my_goals if g in curr_boxes_set)
            initial_score = sum(1 for g in my_goals if g in set(boxes))
            
            if current_score > initial_score and len(path) > 0:
                return path[0]
                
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
                    queue.append((next_search_state, path + [action_name]))
                    
        return "Stay"

def get_agent_instance():
    return Agent1Controller(agent_id=1)