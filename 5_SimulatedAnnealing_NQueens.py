# Simulated Annealing

import random
import math

random.seed(42)

def calculate_cost(board):
    conflicts = 0

    for i in range(8):
        for j in range(i + 1, 8):
            if board[i] == board[j] or abs(board[i] - board[j]) == abs(i - j):
                conflicts += 1

    return conflicts


def print_board(board):
    for row in range(8):
        for col in range(8):
            if board[col] == row:
                print("Q", end=" ")
            else:
                print(".", end=" ")
        print()


def simulated_annealing():
    current = [random.randint(0, 7) for i in range(8)]
    best = current[:]

    print("Initial State:")
    print_board(current)
    print("Initial attacking pairs:", calculate_cost(current))
    print()

    temperature = 10
    cooling_rate = 0.99
    steps = 0

    while temperature > 0.001 and steps < 100000:

        if calculate_cost(best) == 0:
            break

        next_state = current[:]

        col = random.randint(0, 7)
        new_row = random.randint(0, 7)

        while new_row == current[col]:
            new_row = random.randint(0, 7)

        next_state[col] = new_row

        delta = calculate_cost(current) - calculate_cost(next_state)

        if delta > 0 or random.random() < math.exp(delta / temperature):
            current = next_state

        if calculate_cost(current) < calculate_cost(best):
            best = current[:]

        temperature *= cooling_rate
        steps += 1

    return best, steps


solution, steps = simulated_annealing()

print("\nFinal Solution:")
print_board(solution)

print("\nAttacking pairs:", calculate_cost(solution))
print("Iterations:", steps)