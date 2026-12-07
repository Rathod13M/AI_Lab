def hill_climbing(graph, values, initial_state):
    current = initial_state

    while graph[current]:
        best_neighbour = current

        for neighbour in graph[current]:
            if values[neighbour] > values[best_neighbour]:
                best_neighbour = neighbour

        if best_neighbour == current:
            break

        current = best_neighbour

    print("Final state:", current)
    print("Value:", values[current])


n = int(input("Enter number of nodes: "))

graph = {}
values = {}

for i in range(n):
    node = input("Enter node name: ")
    values[node] = int(input("Enter value: "))

    neighbours = input("Enter neighbours separated by spaces: ").split()
    graph[node] = neighbours

initial_state = input("Enter initial state: ")

hill_climbing(graph, values, initial_state)