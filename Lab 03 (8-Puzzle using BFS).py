from collections import deque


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


def bfs(start_state):
    queue = deque()
    queue.append(start_state)
    visited = set()

    while queue:
        current_state = queue.popleft()
        state_tuple = tuple(current_state)

        if state_tuple in visited:
            continue

        visited.add(state_tuple)

   
        if current_state == goal_state:
            print("Goal reached!")
            return True

      
        for neighbor in get_neighbors(current_state):
            if tuple(neighbor) not in visited:
                queue.append(neighbor)

    print("Goal not found!")
    return False


start_state = [1, 2, 3,
               4, 0, 6,
               7, 5, 8]

bfs(start_state)
