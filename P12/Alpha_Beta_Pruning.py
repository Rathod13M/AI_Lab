
import math

def alpha_beta(depth, node, maximizing, values, alpha, beta):
    if depth == 3:
        print("Leaf Node:", values[node])
        return values[node]

    if maximizing:
        best = -math.inf

        for i in range(2):
            value = alpha_beta(
                depth + 1,
                node * 2 + i,
                False,
                values,
                alpha,
                beta
            )

            best = max(best, value)
            alpha = max(alpha, best)

            if beta <= alpha:
                print("Pruned remaining branches at node", node)
                break

        return best

    else:
        best = math.inf

        for i in range(2):
            value = alpha_beta(
                depth + 1,
                node * 2 + i,
                True,
                values,
                alpha,
                beta
            )

            best = min(best, value)
            beta = min(beta, best)

            if beta <= alpha:
                print("Pruned remaining branches at node", node)
                break

        return best


print("ALPHA-BETA PRUNING")
print("------------------")

n = int(input("Enter number of leaf nodes (must be 8): "))

if n != 8:
    print("Please enter exactly 8 leaf nodes.")
else:
    values = []

    for i in range(n):
        value = int(input("Enter value of leaf node " + str(i + 1) + ": "))
        values.append(value)

    print("\nLeaf Node Values:", values)

    result = alpha_beta(
        0, 0, True, values,
        -math.inf, math.inf
    )

    print("\nOptimal Value:", result)
