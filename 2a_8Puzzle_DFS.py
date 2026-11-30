# 8 Puzzle

def print_board(state):
    for i in range(0, 9, 3):
        print(state[i:i+3])
    print()


def get_neighbors(state):
    neighbors = []

    zero = state.index(0)
    row = zero // 3
    col = zero % 3

    moves = [
        (-1, 0),  # up
        (1, 0),   # down
        (0, -1),  # left
        (0, 1)    # right
    ]

    for dr, dc in moves:
        new_row = row + dr
        new_col = col + dc

        if 0 <= new_row < 3 and 0 <= new_col < 3:
            new_zero = new_row * 3 + new_col

            new_state = list(state)
            new_state[zero], new_state[new_zero] = \
                new_state[new_zero], new_state[zero]

            neighbors.append(tuple(new_state))

    return neighbors


def dfs(state, goal, depth, path, visited):
    if state == goal:
        return path

    if depth == 0:
        return None

    for next_state in get_neighbors(state):

        if next_state not in visited:
            visited.add(next_state)
            path.append(next_state)

            result = dfs(
                next_state,
                goal,
                depth - 1,
                path,
                visited
            )

            if result:
                return result

            path.pop()
            visited.remove(next_state)

    return None


start = (
    5, 4, 0,
    6, 1, 8,
    7, 3, 2
)

goal = (
    0, 1, 2,
    3, 4, 5,
    6, 7, 8
)


max_depth = 24

solution = dfs(
    start,
    goal,
    max_depth,
    [start],
    {start}
)


if solution:
    print("Solution found!")
    print("Number of moves:", len(solution) - 1)
    print()

    for i, state in enumerate(solution):
        print("Step", i)
        print_board(state)
else:
    print("No solution found within depth limit.")