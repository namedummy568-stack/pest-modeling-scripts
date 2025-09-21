
import random

class PestPopulation:
    def __init__(self, initial_size, growth_rate, carrying_capacity):
        self.size = initial_size
        self.growth_rate = growth_rate
        self.carrying_capacity = carrying_capacity

    def simulate_growth(self, steps):
        for _ in range(steps):
            self.size += self.growth_rate * self.size * (1 - self.size / self.carrying_capacity)
            self.size = max(0, int(self.size)) # Ensure population is non-negative integer
        return self.size

def calculate_pest_resistance(pest_data):
    """
    Calculates pest resistance based on given pest data.
    This is a placeholder function and needs actual implementation.
    """
    print(f"Calculating pest resistance for: {pest_data}")
    return 0.5 # Placeholder resistance value

def run_simulation(initial_size, growth_rate, carrying_capacity, steps):
    population = PestPopulation(initial_size, growth_rate, carrying_capacity)
    final_size = population.simulate_growth(steps)
    print(f"Final pest population after {steps} steps: {final_size}")
    return final_size

if __name__ == "__main__":
    run_simulation(initial_size=100, growth_rate=0.1, carrying_capacity=1000, steps=50)
    # Example usage of the new function
    resistance = calculate_pest_resistance({"species": "aphid", "generation": 10})
    print(f"Pest resistance: {resistance}")
