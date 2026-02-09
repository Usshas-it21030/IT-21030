import heapq


goal_state = [1, 2, 3,
              4, 5, 6,
              7, 8, 0]


def heuristic(state):
    count = 0
    for i in range(9):
        if state[i] != 0 and state[i] != goal_state[i]:
            count += 1
    return count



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


def a_star(start_state):
    visited = set()
    

    pq = []
    g = 0
    f = g + heuristic(start_state)
    heapq.heappush(pq, (f, g, start_state))

    while pq:
        f, g, current_state = heapq.heappop(pq)
        state_tuple = tuple(current_state)

        if state_tuple in visited:
            continue

        visited.add(state_tuple)

       
        if current_state == goal_state:
            print("Goal reached!")
            print("Total moves:", g)
            return True

      
        for neighbor in get_neighbors(current_state):
            if tuple(neighbor) not in visited:
                new_g = g + 1
                new_f = new_g + heuristic(neighbor)
                heapq.heappush(pq, (new_f, new_g, neighbor))

    print("Goal not found!")
    return False



start_state = [1, 2, 3,
               4, 0, 6,
               7, 5, 8]

a_star(start_state)
