
graph = {
    'A': {'type': 'OR', 'children': ['B', 'C']},
    'B': {'type': 'AND', 'children': ['D', 'E']},
    'C': {'type': 'OR', 'children': ['F']},
    'D': {'type': 'OR', 'children': []},
    'E': {'type': 'OR', 'children': []},
    'F': {'type': 'OR', 'children': []}
}


heuristic = {
    'A': 10,
    'B': 6,
    'C': 4,
    'D': 0,
    'E': 0,
    'F': 0
}


solution = {}

def ao_star(node):
    
    if not graph[node]['children']:
        return heuristic[node]

    node_type = graph[node]['type']
    children = graph[node]['children']

    
    if node_type == 'OR':
        min_cost = float('inf')
        best_child = None

        for child in children:
            cost = ao_star(child)
            if cost < min_cost:
                min_cost = cost
                best_child = child

        solution[node] = best_child
        heuristic[node] = min_cost
        return heuristic[node]

    elif node_type == 'AND':
        total_cost = 0
        solution[node] = []

        for child in children:
            cost = ao_star(child)
            total_cost += cost
            solution[node].append(child)

        heuristic[node] = total_cost
        return heuristic[node]


start_node = 'A'
cost = ao_star(start_node)

print("Minimum cost from node A:", cost)
print("Solution path:")
for node in solution:
    print(node, "->", solution[node])
