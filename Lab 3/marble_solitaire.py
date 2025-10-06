import heapq
from typing import List, Tuple, Optional, Callable, Set


class Node:
    def __init__(self, state, parent=None, g=0, h=0):
        self.state = state
        self.parent = parent
        self.g = g
        self.h = h
        self.f = g + h

    def __lt__(self, other):
        return self.f < other.f


def reconstruct_path(node: Node) -> List:
    path = []
    while node:
        path.append(node.state)
        node = node.parent
    return path[::-1]


# ------------------------
# A* Search
# ------------------------
def astar(start_state, goal_state, heuristic: Callable) -> Optional[List]:
    start_node = Node(start_state, g=0, h=heuristic(start_state, goal_state))
    frontier = []
    heapq.heappush(frontier, start_node)
    explored: Set = set()

    while frontier:
        current = heapq.heappop(frontier)

        if current.state == goal_state:
            return reconstruct_path(current)

        explored.add(tuple(map(tuple, current.state)))

        for succ_state in successors(current.state):
            if tuple(map(tuple, succ_state)) in explored:
                continue
            g = current.g + 1
            h = heuristic(succ_state, goal_state)
            child = Node(succ_state, parent=current, g=g, h=h)
            heapq.heappush(frontier, child)

    return None


# ------------------------
# Best-First Search
# ------------------------
def bestfs(start_state, goal_state, heuristic: Callable) -> Optional[List]:
    class BFNode:
        def __init__(self, state, parent=None, h=0):
            self.state = state
            self.parent = parent
            self.h = h

        def __lt__(self, other):
            return self.h < other.h

    start_node = BFNode(start_state, h=heuristic(start_state, goal_state))
    frontier = []
    heapq.heappush(frontier, start_node)
    explored: Set = set()

    while frontier:
        current = heapq.heappop(frontier)

        if tuple(map(tuple, current.state)) in explored:
            continue

        if current.state == goal_state:
            return reconstruct_path(current)

        explored.add(tuple(map(tuple, current.state)))

        for succ_state in successors(current.state):
            if tuple(map(tuple, succ_state)) not in explored:
                h = heuristic(succ_state, goal_state)
                child = BFNode(succ_state, parent=current, h=h)
                heapq.heappush(frontier, child)

    return None


# ------------------------
# Successors (real Marble Solitaire moves)
# ------------------------
def successors(state: List[List[int]]) -> List[List[List[int]]]:
    succs = []
    n = len(state)
    directions = [(0, 2), (0, -2), (2, 0), (-2, 0)]  # right, left, down, up

    for i in range(n):
        for j in range(n):
            if state[i][j] == 1:  # peg exists
                for di, dj in directions:
                    ni, nj = i + di, j + dj   # landing cell
                    mi, mj = i + di // 2, j + dj // 2  # jumped cell
                    if 0 <= ni < n and 0 <= nj < n:
                        if state[ni][nj] == 0 and state[mi][mj] == 1:
                            # valid jump
                            new_state = [row[:] for row in state]
                            new_state[i][j] = 0      # remove from source
                            new_state[mi][mj] = 0    # remove jumped peg
                            new_state[ni][nj] = 1    # place at landing
                            succs.append(new_state)
    return succs


# ------------------------
# Heuristic (number of pegs left - 1)
# ------------------------
def heuristic_pegs(state, goal_state) -> int:
    return sum(cell == 1 for row in state for cell in row) - 1


# ------------------------
# Pretty Print Board
# ------------------------
def print_board(board: List[List[int]]):
    for row in board:
        print(" ".join("." if c == -1 else str(c) for c in row))
    print()


# ------------------------
# Main Run for 7x7 Board
# ------------------------
if __name__ == "__main__":
    start = [
    [-1,-1,1,1,1,-1,-1],
    [-1,-1,1,1,1,-1,-1],
    [ 1, 1,1,1,1, 1, 1],
    [ 1, 1,1,0,1, 1, 1],
    [ 1, 1,1,1,1, 1, 1],
    [-1,-1,1,1,1,-1,-1],
    [-1,-1,1,1,1,-1,-1]
]


    goal = [
    [-1,-1,0,0,0,-1,-1],
    [-1,-1,0,0,0,-1,-1],
    [ 0, 0,0,0,0, 0, 0],
    [ 0, 0,0,1,0, 0, 0],
    [ 0, 0,0,0,0, 0, 0],
    [-1,-1,0,0,0,-1,-1],
    [-1,-1,0,0,0,-1,-1]
]

    print("A* Search:")
    path_astar = astar(start, goal, heuristic_pegs)
    if path_astar:
        print("Solution path length:", len(path_astar))
    else:
        print("No solution found")

    print("\nBest-First Search:")
    path_bestfs = bestfs(start, goal, heuristic_pegs)
    if path_bestfs:
        print("Solution path length:", len(path_bestfs))
    else:
        print("No solution found")
