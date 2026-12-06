
# Name: Prajwal Vasantha Kumar
# USN: 1BM24CS210
# Program: Particle Swarm Optimization
# Application: Power System Optimization

import random
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

print("Name: Prajwal Vasantha Kumar")
print("USN: 1BM24CS210")
print("Program: Particle Swarm Optimization")
print("------------------------------------------")

# Power demand
demand = 699.99

# Generator limits
lower = [100, 100]
upper = [400, 400]

# Fuel cost coefficients
a = [0.001, 0.001, 0.001]
b = [7.4895, 7.38476, 7.72576]
c = [100, 150, 266.2145213]

# PSO parameters
particles = 30
iterations = 500
w = 0.7
c1 = 1.5
c2 = 1.5

random.seed(42)

# Fitness function
def fitness(position):
    p1 = position[0]
    p2 = position[1]
    p3 = demand - p1 - p2

    if p3 < 50 or p3 > 300:
        return 1e9

    power = [p1, p2, p3]

    cost = 0
    for i in range(3):
        cost += a[i] * power[i]**2 + b[i] * power[i] + c[i]

    return cost

# Initialize particles
position = []
velocity = []

for i in range(particles):
    pos = [
        random.uniform(lower[0], upper[0]),
        random.uniform(lower[1], upper[1])
    ]

    vel = [
        random.uniform(-20, 20),
        random.uniform(-20, 20)
    ]

    position.append(pos)
    velocity.append(vel)

# Initialize personal best
pbest = [p[:] for p in position]
pbest_fitness = [fitness(p) for p in position]

# Initialize global best
best_index = pbest_fitness.index(min(pbest_fitness))
gbest = pbest[best_index][:]
gbest_fitness = pbest_fitness[best_index]

# Store convergence values
convergence = []

# PSO iterations
for iteration in range(iterations):

    for i in range(particles):

        for j in range(2):

            r1 = random.random()
            r2 = random.random()

            velocity[i][j] = (
                w * velocity[i][j]
                + c1 * r1 * (pbest[i][j] - position[i][j])
                + c2 * r2 * (gbest[j] - position[i][j])
            )

            position[i][j] += velocity[i][j]

            position[i][j] = max(
                lower[j],
                min(upper[j], position[i][j])
            )

        current_fitness = fitness(position[i])

        # Update personal best
        if current_fitness < pbest_fitness[i]:
            pbest[i] = position[i][:]
            pbest_fitness[i] = current_fitness

        # Update global best
        if current_fitness < gbest_fitness:
            gbest = position[i][:]
            gbest_fitness = current_fitness

    # Store best fitness in each iteration
    convergence.append(gbest_fitness)

# Calculate final generator outputs
p1 = gbest[0]
p2 = gbest[1]
p3 = demand - p1 - p2

# Output
print("\nPower System Optimization:")
print("------------------------------------------")

print("Generator 1 Power Output:", round(p1, 2), "MW")
print("Generator 2 Power Output:", round(p2, 2), "MW")
print("Generator 3 Power Output:", round(p3, 2), "MW")

print("Total Power Generated:",
      round(p1 + p2 + p3, 2), "MW")

print("Minimum Total Fuel Cost:",
      round(gbest_fitness, 2), "/hr")

print("------------------------------------------")

print("Global Best Position:",
      [round(p1, 2), round(p2, 2), round(p3, 2)])

# Plot convergence graph
plt.figure(figsize=(9, 5))

plt.plot(
    range(1, iterations + 1),
    convergence,
    label="Global Best Fitness"
)

plt.xlabel("Iterations")
plt.ylabel("Minimum Fuel Cost")
plt.title("PSO Convergence Graph - Power System Optimization")

plt.legend()
plt.grid(True)

# Save graph
plt.savefig("pso_graph.png", dpi=150)
plt.close()

print("\nGraph saved as pso_graph.png")
