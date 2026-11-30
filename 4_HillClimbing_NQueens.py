# Hill Climbing 4-queens Problem

# Calculate attacking pairs
def heuristic(state):
    conflicts = 0
    n = len(state)

    for i in range(n):
        for j in range(i + 1, n):
            if abs(state[i] - state[j]) == abs(i - j):
                conflicts += 1

    return conflicts


# Generate neighbors by swapping two queens
def get_neighbors(state):
    neighbors = []
    n = len(state)

    for i in range(n):
        for j in range(i + 1, n):
            neighbor = state.copy()
            neighbor[i], neighbor[j] = neighbor[j], neighbor[i]
            neighbors.append(neighbor)

    return neighbors


# Hill climbing algorithm
def hill_climbing(state):
    current = state

    while True:
        neighbors = get_neighbors(current)
        neighbor = min(neighbors, key=heuristic)

        if heuristic(neighbor) >= heuristic(current):
            return current

        current = neighbor

        if heuristic(current) == 0:
            return current


# Custom input
n = int(input("Enter the number of queens: "))

print(f"Enter row positions for {n} queens (0 to {n-1}):")
state = list(map(int, input().split()))

if n < 2 or len(state) != n or any(x not in range(n) for x in state) or len(set(state)) != n:
    print("Invalid input! Enter", n, "distinct numbers from 0 to", n - 1)
else:
    print("Initial state:", state)
    print("Initial conflicts:", heuristic(state))

    solution = hill_climbing(state)

    print("Final state:", solution)
    print("Final conflicts:", heuristic(solution))

    if heuristic(solution) == 0:
        print("Solution found!")
    else:
        print("Stuck at a local optimum. Try another initial state.")

