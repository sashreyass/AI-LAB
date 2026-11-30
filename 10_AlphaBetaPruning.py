# Alpha Beta Pruning

def alpha_beta(node, alpha, beta, is_max, path):

    if isinstance(node, int):
        print("Visited:", path, "Value:", node)
        return node

    if is_max:
        value = float('-inf')

        for i, child in enumerate(node):
            value = max(value, alpha_beta(
                child, alpha, beta, False, path + [i+1]
            ))

            alpha = max(alpha, value)

            if alpha >= beta:
                print("Pruned:", path, "Remaining children")
                break

        return value

    else:
        value = float('inf')

        for i, child in enumerate(node):
            value = min(value, alpha_beta(
                child, alpha, beta, True, path + [i+1]
            ))

            beta = min(beta, value)

            if alpha >= beta:
                print("Pruned:", path, "Remaining children")
                break

        return value


tree = [
    [[10, 9], [14, 18]],
    [[5, 4], [50, 3]]
]

result = alpha_beta(tree, float('-inf'), float('inf'), True, [])

print("\nFinal MAX value:", result)