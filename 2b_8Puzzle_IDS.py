# 8 Puzzle

#IDS

def print_puzzle(state):
    for i in range(0, 9, 3):
        print(state[i:i+3])
    print()


# Generate possible moves
def get_next_states(state):
    next_states = []

    # Find blank position
    zero_pos = state.index(0)

    row = zero_pos // 3
    col = zero_pos % 3

    # Up, Down, Left, Right
    moves = [
        (-1, 0),  # Up
        (1, 0),   # Down
        (0, -1),  # Left
        (0, 1)    # Right
    ]

    for dr, dc in moves:

        new_row = row + dr
        new_col = col + dc

        # Check valid position
        if 0 <= new_row < 3 and 0 <= new_col < 3:

            new_pos = new_row * 3 + new_col

            new_state = list(state)

            # Swap blank with the new position
            new_state[zero_pos], new_state[new_pos] = \
                new_state[new_pos], new_state[zero_pos]

            next_states.append(tuple(new_state))

    return next_states


# Depth Limited Search
def depth_limited_search(state, goal, limit, path):

    # Goal test
    if state == goal:
        return path

    # Depth limit reached
    if limit == 0:
        return None

    # Generate next states
    for next_state in get_next_states(state):

        # Avoid states already in current path
        if next_state not in path:

            result = depth_limited_search(
                next_state,
                goal,
                limit - 1,
                path + [next_state]
            )

            if result is not None:
                return result

    return None


# Iterative Deepening Search
def ids(start, goal):

    depth = 0

    while True:

        print("Searching at depth:", depth)

        path = depth_limited_search(
            start,
            goal,
            depth,
            [start]
        )

        # Goal found
        if path is not None:
            return path

        depth += 1


# -----------------------------
# Main Program
# -----------------------------

print("Enter initial state (use 0 for blank):")
start = tuple(map(int, input().split()))

print("Enter goal state (use 0 for blank):")
goal = tuple(map(int, input().split()))

# Check input
if len(start) != 9 or len(goal) != 9:
    print("Please enter exactly 9 numbers.")

else:

    solution = ids(start, goal)

    print("\nSolution Found!")
    print("Number of moves:", len(solution) - 1)

    print("\nSteps:\n")

    for i, state in enumerate(solution):

        print("Step", i)
        print_puzzle(state)
