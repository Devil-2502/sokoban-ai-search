class Node:
    def __init__(self, state, parent=None, action=None, path_cost=0):
        self.state = state
        self.parent = parent
        self.action = action
        self.path_cost = path_cost

    def __repr__(self):
        return f"Node(state={self.state}, action={self.action}, path_cost={self.path_cost})"

    def get_path_actions(self):
        "Trả về list các action từ node gốc tới node hiện tại"
        actions = []
        node = self
        while node.parent is not None:
            actions.append(node.action)
            node = node.parent
        actions.reverse()
        return actions

    def get_path_states(self):
        "Trả về list các state từ node gốc tới node hiện tại"
        states = []
        node = self
        while node is not None:
            states.append(node.state)
            node = node.parent
        states.reverse()
        return states