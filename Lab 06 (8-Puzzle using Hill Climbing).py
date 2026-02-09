
goal_state = [1, 2, 3,
              4, 5, 6,
              7, 8, 0]


def heuristic(state):
    count = 0
    for i in range(9):
        if state[i] != 0 and state[i] != goal_state[i]:
            count += 1
    return count


# Possible moves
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

        # Boundary conditions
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


def hill_climbing(start_state):
    current_state = start_state
    current_h = heuristic(current_state)

    while True:
        neighbors = get_neighbors(current_state)


        best_neighbor = None
        best_h = current_h

        for neighbor in neighbors:
            h = heuristic(neighbor)
            if h < best_h:
                best_h = h
                best_neighbor = neighbor

        
        if best_neighbor is None:
            break

        current_state = best_neighbor
        current_h = best_h


    if current_state == goal_state:
        print("Goal reached!")
    else:
        print("Stopped at local optimum.")

    print("Final state:", current_state)
    print("Heuristic value:", current_h)



start_state = [1, 2, 3,
               4, 0, 6,
               7, 5, 8]

hill_climbing(start_state)
