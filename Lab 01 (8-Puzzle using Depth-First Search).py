from collections import deque
from inspect import stack

goal_state = [1, 2, 3,
              4, 5, 6,
              7, 8, 0]

moves = {
    "up": -3,
    "down": 3,
    "left": -1,
    "right": 1
}

def get_neighbors(state):
    neighbors = []
    zero_index = state.index(0)

    for move, position in moves.items():
        new_index = zero_index + position

        if move == "left" and zero_index % 3 == 0:
            continue
        if move == "right" and zero_index % 3 == 2:
            continue
        if new_index < 0 or new_index >= 9:
            continue

        new_state = state.copy()
        new_state[zero_index], new_state[new_index] = new_state[new_index], new_state[zero_index]
        neighbors.append(new_state)

    return neighbors


def dfs(start_state, max_depth=20):
    stackwns = [(start_state, 0)]
    visited = set()

    while stack:
        current_state, depth = stack.pop()
        state_tuple = tuple(current_state)

        if state_tuple in visited:
            continue

        visited.add(state_tuple)

        # Goal check
        if current_state == goal_state:
            print("Goal reached!")
            return True

        if depth < max_depth:
            for neighbor in get_neighbors(current_state):
                stack.append((neighbor, depth + 1))

    print("Goal not found within depth limit.")
    return False


start_state = [1, 2, 3,
               4, 0, 6,
               7, 5, 8]

dfs(start_state)
