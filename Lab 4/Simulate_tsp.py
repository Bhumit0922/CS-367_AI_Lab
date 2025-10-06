import math
import random

def total_distance(tour, distance_matrix):
    distance = 0
    n = len(tour)
    for i in range(n):
        distance += distance_matrix[tour[i]][tour[(i + 1) % n]]  
    return distance

def simulated_annealing_tsp(cities, distance_matrix, initial_temp=1000, stopping_temp=1e-6, cooling_rate=0.995):
    current_tour = cities[:]  
    best_tour = current_tour[:]
    temperature = initial_temp

    while temperature > stopping_temp:

        i, j = sorted(random.sample(range(len(cities)), 2))

        new_tour = current_tour[:]
        new_tour[i:j+1] = reversed(new_tour[i:j+1])

        current_distance = total_distance(current_tour, distance_matrix)
        new_distance = total_distance(new_tour, distance_matrix)
        
        if new_distance < current_distance:
            current_tour = new_tour
            if new_distance < total_distance(best_tour, distance_matrix):
                best_tour = new_tour
        else:

            if random.random() < math.exp((current_distance - new_distance) / temperature):
                current_tour = new_tour

        temperature *= cooling_rate

    return best_tour, total_distance(best_tour, distance_matrix)


if __name__ == "__main__":

    distance_matrix = [
        [0, 2, 9, 10, 7],
        [2, 0, 6, 4, 3],
        [9, 6, 0, 8, 5],
        [10, 4, 8, 0, 6],
        [7, 3, 5, 6, 0]
    ]
    
    cities = list(range(len(distance_matrix))) 
    
    best_tour, best_distance = simulated_annealing_tsp(
        cities,
        distance_matrix,
        initial_temp=1000,
        stopping_temp=1e-6,
        cooling_rate=0.995
    )
    
    print("Best Tour Found:", best_tour)
    print("Total Distance:", best_distance)
