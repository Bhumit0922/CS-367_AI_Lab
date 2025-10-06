import heapq

class Node:
    def __init__(self, state, parent=None, g=0, h=0):
        self.state = state
        self.parent = parent
        self.g = g
        self.h = h
        self.f = g + h

    def __lt__(self, other):
        return self.f < other.f

def manhattan(state, goal):
    distance = 0
    for num in range(1, 9):
        x1, y1 = divmod(state.index(num), 3)
        x2, y2 = divmod(goal.index(num), 3)
        distance += abs(x1 - x2) + abs(y1 - y2)
    return distance

def get_successors(state):
    successors = []
    zero_index = state.index(0)
    x, y = divmod(zero_index, 3)
    moves = [(-1,0),(1,0),(0,-1),(0,1)]
    for dx, dy in moves:
        nx, ny = x + dx, y + dy
        if 0 <= nx < 3 and 0 <= ny < 3:
            new_index = nx*3 + ny
            new_state = list(state)
            new_state[zero_index], new_state[new_index] = new_state[new_index], new_state[zero_index]
            successors.append(tuple(new_state))
    return successors

def a_star(start_state, goal_state):
    start_node = Node(start_state, g=0, h=manhattan(start_state, goal_state))
    open_list = []
    heapq.heappush(open_list, start_node)
    visited = set()

    while open_list:
        node = heapq.heappop(open_list)
        if node.state in visited:
            continue
        visited.add(node.state)

        if node.state == goal_state:
            path = []
            while node:
                path.append(node.state)
                node = node.parent
            return path[::-1]

        for succ in get_successors(node.state):
            if succ not in visited:
                g = node.g + 1
                h = manhattan(succ, goal_state)
                heapq.heappush(open_list, Node(succ, parent=node, g=g, h=h))
    return None

def print_grid(state):
    for i in range(0, 9, 3):
        print(state[i:i+3])
    print()

# --- User Input ---
print("Enter the initial state (0 = empty):")
initial = tuple(map(int, input().split()))
print("Enter the goal state (0 = empty):")
goal = tuple(map(int, input().split()))

solution = a_star(initial, goal)
if solution:
    print(f"\nSolution found in {len(solution)-1} moves:")
    for state in solution:
        print_grid(state)
else:
    print("No solution found")
