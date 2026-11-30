# 8 Puzzle using g(n): Depth of the node, h(n): Manhattan distance
import heapq

GOAL = (1, 2, 3,
        8, 0, 4,
        7, 6, 5)


# Calculate Manhattan distance
def manhattan_distance(state):

    distance = 0

    for i in range(9):

        # Ignore blank
        if state[i] == 0:
            continue

        # Current position
        current_row = i // 3
        current_col = i % 3

        # Goal position
        goal_index = GOAL.index(state[i])

        goal_row = goal_index // 3
        goal_col = goal_index % 3

        # Manhattan distance
        distance += abs(current_row - goal_row)
        distance += abs(current_col - goal_col)

    return distance


# Generate possible moves
def get_neighbors(state):

    neighbors = []

    zero = state.index(0)

    row = zero // 3
    col = zero % 3

    moves = []

    if row > 0:
        moves.append(zero - 3)      # Up

    if row < 2:
        moves.append(zero + 3)      # Down

    if col > 0:
        moves.append(zero - 1)      # Left

    if col < 2:
        moves.append(zero + 1)      # Right

    for new_pos in moves:

        new_state = list(state)

        new_state[zero], new_state[new_pos] = \
            new_state[new_pos], new_state[zero]

        neighbors.append(tuple(new_state))

    return neighbors


# Print puzzle
def print_puzzle(state):

    for i in range(0, 9, 3):
        print(state[i], state[i + 1], state[i + 2])

    print()


# A* algorithm
def a_star(start):

    # Priority queue
    # (f, g, state)

    pq = []

    g = 0
    h = manhattan_distance(start)
    f = g + h

    heapq.heappush(pq, (f, g, start))

    parent = {start: None}
    cost = {start: 0}

    while pq:

        f, g, current = heapq.heappop(pq)

        # Goal reached
        if current == GOAL:

            path = []

            while current is not None:
                path.append(current)
                current = parent[current]

            path.reverse()

            return path

        # Generate neighboring states
        for neighbor in get_neighbors(current):

            new_g = g + 1

            if neighbor not in cost or new_g < cost[neighbor]:

                cost[neighbor] = new_g

                h = manhattan_distance(neighbor)

                f = new_g + h

                parent[neighbor] = current

                heapq.heappush(
                    pq,
                    (f, new_g, neighbor)
                )

    return None


# Main
start = tuple(map(int, input(
    "Enter 9 numbers (0 for blank): "
).split()))

path = a_star(start)

if path is None:

    print("No solution.")

else:

    print("\nSolution found!")
    print("Number of moves:", len(path) - 1)

    for i, state in enumerate(path):

        print("Step", i)

        print_puzzle(state)