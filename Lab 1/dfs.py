def dfs(start, goal, get_successors):
    """
    Depth-First Search algorithm.
    :param start: Starting state
    :param goal: Goal state
    :param get_successors: Function to return valid successors of a state
    :return: Path from start to goal, or None if no solution
    """
    stack = [(start, [start])]
    visited = set()

    while stack:
        current, path = stack.pop()  # DFS uses LIFO
        if current == goal:
            return path
        if current not in visited:
            visited.add(current)
            for successor in get_successors(current):
                if successor not in visited:
                    stack.append((successor, path + [successor]))
    return None

# --- User Input for Graph ---
graph = {}
num_nodes = int(input("Enter number of nodes in the graph: "))

for _ in range(num_nodes):
    node = input("Enter node name: ")
    neighbors = input(f"Enter neighbors of {node} separated by space: ").split()
    graph[node] = neighbors

# Function to get successors from the graph
def get_successors(node):
    return graph.get(node, [])

# Input start and goal nodes
start_node = input("Enter start node: ")
goal_node = input("Enter goal node: ")

# Run DFS
path = dfs(start_node, goal_node, get_successors)

if path:
    print("Path found:", path)
else:
    print("No solution found")
