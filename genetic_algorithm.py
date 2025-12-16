import random

# CONFIGURATION
TARGET_PHRASE = "Hello World"
POPULATION_SIZE = 100
MUTATION_RATE = 0.01


def create_genome():
    """Generates a random string of the same length as target."""
    chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ "
    return [random.choice(chars) for _ in range(len(TARGET_PHRASE))]


def fitness(genome):
    """Calculates how many characters match the target."""
    matches = 0
    for i in range(len(TARGET_PHRASE)):
        if genome[i] == TARGET_PHRASE[i]:
            matches += 1
    return matches


def selection(population):
    """Selects the best performing genomes to be parents."""
    # Sort by fitness (highest first) and take the top 50%
    sorted_pop = sorted(population, key=fitness, reverse=True)
    return sorted_pop[:int(POPULATION_SIZE * 0.5)]


def crossover(parent1, parent2):
    """Combines two parents to create a child."""
    split_idx = random.randint(1, len(TARGET_PHRASE) - 1)
    child = parent1[:split_idx] + parent2[split_idx:]
    return child


def mutate(genome):
    """Randomly changes a character based on mutation rate."""
    chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ "
    for i in range(len(genome)):
        if random.random() < MUTATION_RATE:
            genome[i] = random.choice(chars)
    return genome


# --- MAIN EXECUTION ---
if __name__ == "__main__":
    # 1. Initialize Population
    population = [create_genome() for _ in range(POPULATION_SIZE)]
    generation = 1

    found = False

    print(f"Target: {TARGET_PHRASE}")
    print("-------------------------")

    while not found:
        # Check if we have a winner
        population = sorted(population, key=fitness, reverse=True)
        best_match = "".join(population[0])

        print(f"Gen {generation}: {best_match}")

        if best_match == TARGET_PHRASE:
            print("\nResult: Match Found!")
            found = True
            break

        # 2. Selection
        parents = selection(population)

        # 3. Crossover & 4. Mutation
        new_generation = []
        # Keep the absolute best (Elitism)
        new_generation.extend(parents[:10])

        # Fill the rest
        while len(new_generation) < POPULATION_SIZE:
            p1 = random.choice(parents)
            p2 = random.choice(parents)
            child = crossover(p1, p2)
            child = mutate(child)
            new_generation.append(child)

        population = new_generation
        generation += 1