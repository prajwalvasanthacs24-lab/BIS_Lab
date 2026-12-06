
# Name: Prajwal Vasantha Kumar
# USN: 1BM24CS210
# Program: Ant Colony Optimization
# Application: Route Optimization

import random

print("Name: Prajwal Vasantha Kumar")
print("USN: 1BM24CS210")
print("Program: Ant Colony Optimization")
print("--------------------------------------")

# Distance matrix
distance = [
    [0, 12, 20, 15],
    [12, 0, 10, 25],
    [20, 10, 0, 30],
    [15, 25, 30, 0]
]

cities = [
    "Warehouse",
    "Customer A",
    "Customer B",
    "Customer C"
]

# ACO parameters
ants = 10
iterations = 50
alpha = 1
beta = 2
evaporation = 0.5
Q = 100

n = len(distance)

random.seed(42)

# Initialize pheromone levels
pheromone = [
    [1.0 if i != j else 0 for j in range(n)]
    for i in range(n)
]

best_route = None
best_distance = float('inf')

# Ant Colony Optimization
for iteration in range(iterations):

    all_routes = []

    # Each ant constructs a route
    for ant in range(ants):

        route = [0]

        while len(route) < n:

            current = route[-1]

            # Find unvisited cities
            unvisited = [
                city for city in range(n)
                if city not in route
            ]

            # Calculate selection probabilities
            probabilities = []

            for city in unvisited:

                p = (
                    pheromone[current][city] ** alpha
                    * (1 / distance[current][city]) ** beta
                )

                probabilities.append(p)

            # Select next city
            next_city = random.choices(
                unvisited,
                weights=probabilities
            )[0]

            route.append(next_city)

        # Return to starting city
        route.append(0)

        # Calculate route distance
        total_distance = 0

        for i in range(len(route) - 1):
            total_distance += distance[route[i]][route[i + 1]]

        all_routes.append((route, total_distance))

        # Update best route
        if total_distance < best_distance:

            best_distance = total_distance
            best_route = route[:]

    # Pheromone evaporation
    for i in range(n):
        for j in range(n):
            pheromone[i][j] *= (1 - evaporation)

    # Update pheromone based on route quality
    for route, total_distance in all_routes:

        deposit = Q / total_distance

        for i in range(len(route) - 1):

            a = route[i]
            b = route[i + 1]

            pheromone[a][b] += deposit
            pheromone[b][a] += deposit

# Display optimal route
print("\nRoute Optimization:")
print("--------------------------------------")

route_names = [cities[i] for i in best_route]

print("Optimal Route:", " -> ".join(route_names))

print("Total Driving Time:",
      best_distance, "minutes")

print("--------------------------------------")
