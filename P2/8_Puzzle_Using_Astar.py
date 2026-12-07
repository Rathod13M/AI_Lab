

import heapq

def manhattan_distance(state, goal):
    distance = 0

    for i, tile in enumerate(state):
        if tile != 0:
            current_row = i // 3
            current_col = i % 3
            goal_index = goal.index(tile)
            goal_row = goal_index // 3
            goal_col = goal_index % 3

            distance += abs(current_row - goal_row)
            distance += abs(current_col - goal_col)

    return distance

def is_solvable(state, goal):
    tiles = [x for x in state if x != 0]
    goal_tiles = [x for x in goal if x != 0]
    goal_order = {tile: i for i, tile in enumerate(goal_tiles)}
    sequence = [goal_order[tile] for tile in tiles]

    inversions = 0
    for i in range(len(sequence)):
        for j in range(i + 1, len(sequence)):
            if sequence[i] > sequence[j]:
                inversions += 1

    return inversions % 2 == 0

def get_successors(state):
    successors = []
    blank = state.index(0)
    row, col = blank // 3, blank % 3

    moves = [
        (-1, 0, "UP"),
        (1, 0, "DOWN"),
        (0, -1, "LEFT"),
        (0, 1, "RIGHT")
    ]

    for dr, dc, action in moves:
        new_row, new_col = row + dr, col + dc

        if 0 <= new_row < 3 and 0 <= new_col < 3:
            new_blank = new_row * 3 + new_col
            new_state = list(state)

            new_state[blank], new_state[new_blank] = (
                new_state[new_blank], new_state[blank]
            )

            successors.append((tuple(new_state), action))

    return successors

def reconstruct_path(parent, state):
    path = []

    while parent[state][0] is not None:
        previous, action = parent[state]
        path.append((action, state))
        state = previous

    path.reverse()
    return path

def a_star(start, goal):
    frontier = []
    h = manhattan_distance(start, goal)

    heapq.heappush(frontier, (h, 0, start))

    explored = set()
    parent = {start: (None, None)}
    g_cost = {start: 0}

    while frontier:
        f, g, state = heapq.heappop(frontier)

        if g != g_cost.get(state):
            continue

        if state in explored:
            continue

        if state == goal:
            return reconstruct_path(parent, state), g

        explored.add(state)

        for child, action in get_successors(state):
            new_g = g + 1

            if child in explored:
                continue

            if new_g < g_cost.get(child, float("inf")):
                g_cost[child] = new_g
                parent[child] = (state, action)

                h = manhattan_distance(child, goal)
                heapq.heappush(
                    frontier, (new_g + h, new_g, child)
                )

    return None, -1

def display_state(state):
    for i in range(0, 9, 3):
        print(" ".join(
            str(x) if x != 0 else "_"
            for x in state[i:i + 3]
        ))
    print()

def main():
    print("8-PUZZLE USING A* SEARCH")
    print("Enter numbers 0 to 8; 0 represents the blank.")

    try:
        start = tuple(map(
            int, input("Enter initial state: ").split()
        ))

        goal = tuple(map(
            int, input("Enter goal state: ").split()
        ))

        if (len(start) != 9 or len(goal) != 9
                or set(start) != set(range(9))
                or set(goal) != set(range(9))):
            print("Invalid input! Each state must contain 0 to 8 once.")
            return

        if not is_solvable(start, goal):
            print("The goal state cannot be reached from the initial state.")
            return

        print("\nInitial State:")
        display_state(start)

        print("Goal State:")
        display_state(goal)

        path, cost = a_star(start, goal)

        if path is None:
            print("No solution found.")
            return

        print("Solution found!")
        print("Number of moves:", cost)
        print("\nSolution steps:")

        for step, (action, state) in enumerate(path, 1):
            print("Step", step, "-", action)
            display_state(state)

        print("Goal reached!")

    except ValueError:
        print("Invalid input! Enter integers separated by spaces.")

if __name__ == "__main__":
    main()
