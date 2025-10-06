from collections import deque

def rabbit_leap_bfs(initial_state, goal_state, get_valid_moves):
    """
    BFS for Rabbit Leap puzzle.
    
    :param initial_state: Tuple representing the initial configuration
    :param goal_state: Tuple representing the goal configuration
    :param get_valid_moves: Function returning new states from a given state
    :return: Path from initial to goal state or None
    """
    queue = deque([(initial_state, [initial_state])])
    visited = set()
    visited.add(initial_state)

    while queue:
        current, path = queue.popleft()
        if current == goal_state:
            return path

        for new_state in get_valid_moves(current):
            if new_state not in visited:
                visited.add(new_state)
                queue.append((new_state, path + [new_state]))
    
    return None

# --- Rabbit Leap Specifics ---

def get_valid_moves(state):
    """
    Generate all valid moves from the current state.
    Rules:
    - A rabbit can move to an adjacent empty space
    - A rabbit can jump over one rabbit into an empty space
    """
    new_states = []
    state = list(state)
    n = len(state)
    for i, c in enumerate(state):
        if c == 'L':
            # Move right
            if i + 1 < n and state[i + 1] == '_':
                new_s = state.copy()
                new_s[i], new_s[i + 1] = new_s[i + 1], new_s[i]
                new_states.append(tuple(new_s))
            elif i + 2 < n and state[i + 1] in ('L','R') and state[i + 2] == '_':
                new_s = state.copy()
                new_s[i], new_s[i + 2] = new_s[i + 2], new_s[i]
                new_states.append(tuple(new_s))
        elif c == 'R':
            # Move left
            if i - 1 >= 0 and state[i - 1] == '_':
                new_s = state.copy()
                new_s[i], new_s[i - 1] = new_s[i - 1], new_s[i]
                new_states.append(tuple(new_s))
            elif i - 2 >= 0 and state[i - 1] in ('L','R') and state[i - 2] == '_':
                new_s = state.copy()
                new_s[i], new_s[i - 2] = new_s[i - 2], new_s[i]
                new_states.append(tuple(new_s))
    return new_states

# --- User Input ---
num_left = int(input("Enter number of left rabbits (L): "))
num_right = int(input("Enter number of right rabbits (R): "))

# Initial and goal states
initial = tuple(['L'] * num_left + ['_'] + ['R'] * num_right)
goal = tuple(['R'] * num_right + ['_'] + ['L'] * num_left)

# Solve using BFS
path = rabbit_leap_bfs(initial, goal, get_valid_moves)

if path:
    print(f"\nSolution found in {len(path)-1} moves:")
    for step in path:
        print(step)
else:
    print("No solution found")
