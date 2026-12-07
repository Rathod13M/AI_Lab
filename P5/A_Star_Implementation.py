
import heapq

def a_star(graph, heuristic, start, goal):

    if start not in graph:
        print("Invalid start node")
        return

    if goal not in graph:
        print("Goal node does not exist")
        return

    open_list = [(heuristic[start], start)]
    g = {start: 0}
    parent = {start: None}

    while open_list:

        f_value, current = heapq.heappop(open_list)

        if f_value != g[current] + heuristic[current]:
            continue

        if current == goal:
            path = []
            node = goal

            while node is not None:
                path.append(node)
                node = parent[node]

            path.reverse()
            print("Optimal Path:", " -> ".join(path))
            print("Total Cost:", g[goal])
            return

        for neighbour, cost in graph[current].items():

            tentative_g = g[current] + cost

            if neighbour not in g or tentative_g < g[neighbour]:
                parent[neighbour] = current
                g[neighbour] = tentative_g

                f = tentative_g + heuristic[neighbour]
                heapq.heappush(open_list, (f, neighbour))

    print("No path exists")


graph = {}

n = int(input("Enter number of nodes: "))

for i in range(n):
    node = input("Enter node name: ").upper()
    graph[node] = {}

for node in graph:
    edges = int(input("Enter number of neighbours of " + node + ": "))

    for i in range(edges):
        neighbour = input("Enter neighbour: ").upper()
        cost = int(input("Enter edge cost: "))
        graph[node][neighbour] = cost

heuristic = {}

for node in graph:
    heuristic[node] = int(input("Enter heuristic value of " + node + ": "))

start = input("Enter start node: ").upper()
goal = input("Enter goal node: ").upper()

a_star(graph, heuristic, start, goal)
