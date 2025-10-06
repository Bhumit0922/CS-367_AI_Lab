import math
import random

def cost_function(state):
    cost = 0
    for i in range(len(state) - 1):
        if abs(state[i] - state[i + 1]) != 1:
            cost += 1
    return cost

def simulated_annealing_jigsaw(initial_state, initial_temp=1000, alpha=0.99, min_temp=0.1):
    T = initial_temp
    Tmin = min_temp
    current_state = initial_state[:]
    current_cost = cost_function(current_state)

    while T > Tmin:

        new_state = current_state[:]
        i, j = random.sample(range(len(new_state)), 2)
        new_state[i], new_state[j] = new_state[j], new_state[i]

        new_cost = cost_function(new_state)
        delta = new_cost - current_cost

        if delta < 0 or random.random() < math.exp(-delta / T):
            current_state = new_state
            current_cost = new_cost

        T *= alpha

    return current_state, current_cost


if __name__ == "__main__":
    correct_state = list(range(1, 10))
    scrambled_state = correct_state[:]
    random.shuffle(scrambled_state)

    print("Initial scrambled puzzle:", scrambled_state)

    final_state, final_cost = simulated_annealing_jigsaw(scrambled_state)

    print("\nFinal arrangement:", final_state)
    print("Final cost:", final_cost)
