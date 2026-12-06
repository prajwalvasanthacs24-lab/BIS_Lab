
# Name: Prajwal Vasantha Kumar
# USN: 1BM24CS210
# Program: Grey Wolf Optimizer
# Application: Portfolio Optimization

import random
import math

print("Name: Prajwal Vasantha Kumar")
print("USN: 1BM24CS210")
print("Program: Grey Wolf Optimizer")
print("----------------------------------------")

# Expected returns of 5 stocks
returns = [0.12, 0.10, 0.15, 0.09, 0.11]

# Covariance matrix
covariance = [
    [0.040, 0.010, 0.012, 0.008, 0.009],
    [0.010, 0.030, 0.009, 0.007, 0.008],
    [0.012, 0.009, 0.050, 0.010, 0.011],
    [0.008, 0.007, 0.010, 0.025, 0.006],
    [0.009, 0.008, 0.011, 0.006, 0.035]
]

# Parameters
wolves = 20
iterations = 5
risk_free = 0.03

random.seed(42)

# Normalize portfolio weights
def normalize(position):
    position = [max(0, x) for x in position]
    total = sum(position)

    if total == 0:
        return [0.2] * 5

    return [x / total for x in position]

# Calculate portfolio return
def portfolio_return(weights):
    return sum(
        weights[i] * returns[i]
        for i in range(5)
    )

# Calculate portfolio risk
def portfolio_risk(weights):
    variance = 0

    for i in range(5):
        for j in range(5):
            variance += (
                weights[i] *
                weights[j] *
                covariance[i][j]
            )

    return math.sqrt(variance)

# Fitness function (Sharpe Ratio)
def fitness(weights):
    ret = portfolio_return(weights)
    risk = portfolio_risk(weights)

    return (ret - risk_free) / risk

# Initialize wolves
population = [
    normalize([random.random() for j in range(5)])
    for i in range(wolves)
]

# Grey Wolf Optimization
for iteration in range(iterations):

    population.sort(key=fitness, reverse=True)

    alpha = population[0][:]
    beta = population[1][:]
    delta = population[2][:]

    a = 2 - iteration * (2 / iterations)

    new_population = []

    for wolf in population:

        new_position = []

        for j in range(5):

            # Alpha position
            r1 = random.random()
            r2 = random.random()
            A1 = 2 * a * r1 - a
            C1 = 2 * r2
            D_alpha = abs(C1 * alpha[j] - wolf[j])
            X1 = alpha[j] - A1 * D_alpha

            # Beta position
            r1 = random.random()
            r2 = random.random()
            A2 = 2 * a * r1 - a
            C2 = 2 * r2
            D_beta = abs(C2 * beta[j] - wolf[j])
            X2 = beta[j] - A2 * D_beta

            # Delta position
            r1 = random.random()
            r2 = random.random()
            A3 = 2 * a * r1 - a
            C3 = 2 * r2
            D_delta = abs(C3 * delta[j] - wolf[j])
            X3 = delta[j] - A3 * D_delta

            # Update position
            new_position.append((X1 + X2 + X3) / 3)

        new_population.append(normalize(new_position))

    population = new_population

    # Identify best wolf
    population.sort(key=fitness, reverse=True)
    alpha = population[0][:]

    print(
        "Iteration", iteration + 1,
        "| Best Sharpe Ratio:",
        round(fitness(alpha), 4)
    )

# Final portfolio
best_weights = alpha

print("\nOptimization Complete")
print("----------------------------------------")

for i in range(5):
    print(
        "Asset", i + 1, ":",
        round(best_weights[i] * 100, 2), "%"
    )

print("----------------------------------------")
print("Best Sharpe Ratio:", round(fitness(best_weights), 4))
print("Portfolio Return:", round(portfolio_return(best_weights) * 100, 2), "%")
print("Portfolio Risk:", round(portfolio_risk(best_weights) * 100, 2), "%")
print("----------------------------------------")
