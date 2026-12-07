
def depth_limited_search(node, goal, graph, limit, path):
    if node == goal:
        return path + [node]

    if limit == 0:
        return "cutoff"

    cutoff_occurred = False

    for child in graph.get(node, []):
        if child not in path:
            result = depth_limited_search(
                child, goal, graph, limit - 1, path + [node]
            )

            if isinstance(result, list):
                return result

            if result == "cutoff":
                cutoff_occurred = True

    if cutoff_occurred:
        return "cutoff"

    return None


def iterative_deepening_search(initial, goal, graph, maximum_depth):
    for depth in range(maximum_depth + 1):
        result = depth_limited_search(
            initial, goal, graph, depth, []
        )

        if isinstance(result, list):
            return result

    return None


def main():
    graph = {}

    n = int(input("Enter number of nodes: "))

    for _ in range(n):
        node = input("Enter node: ").strip()
        children = input(
            "Enter children of " + node + " (space-separated, or -): "
        ).strip()

        graph[node] = [] if children == "-" else children.split()

    initial = input("Enter initial state: ").strip()
    goal = input("Enter goal state: ").strip()
    maximum_depth = int(input("Enter maximum depth: "))

    result = iterative_deepening_search(
        initial, goal, graph, maximum_depth
    )

    if result:
        print("Goal found!")
        print("Solution path:", " -> ".join(result))
        print("Depth:", len(result) - 1)
    else:
        print("Goal not found within the maximum depth.")


if __name__ == "__main__":
    main()
