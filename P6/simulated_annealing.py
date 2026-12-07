import random
import math

def objective(x):
    return (x - 3) ** 2

def generate_neighbour(x):
    return x + random.uniform(-1, 1)

def simulated_annealing(initial_state, initial_temperature,
                        cooling_rate, minimum_temperature,
                        maximum_iterations):

    current_state = initial_state
    current_cost = objective(current_state)

    best_state = current_state
    best_cost = current_cost

    temperature = initial_temperature

    for iteration in range(maximum_iterations):

        if temperature <= minimum_temperature:
            break

        candidate_state = generate_neighbour(current_state)
        candidate_cost = objective(candidate_state)

        delta = candidate_cost - current_cost

        if delta < 0 or random.random() < math.exp(-delta / temperature):
            current_state = candidate_state
            current_cost = candidate_cost

            if current_cost < best_cost:
                best_state = current_state
                best_cost = current_cost

        temperature *= cooling_rate

    return best_state, best_cost


initial_state = float(input("Enter Initial State: "))
initial_temperature = float(input("Enter Initial Temperature: "))
cooling_rate = float(input("Enter Cooling Rate: "))
minimum_temperature = float(input("Enter Minimum Temperature: "))
maximum_iterations = int(input("Enter Maximum Iterations: "))
random_seed = int(input("Enter Random Seed: "))

random.seed(random_seed)

best_state, best_cost = simulated_annealing(
    initial_state,
    initial_temperature,
    cooling_rate,
    minimum_temperature,
    maximum_iterations
)

print(f"Best State (x): approximately {best_state:.6f}")
print(f"Minimum Function Value: approximately {best_cost:.8f}")