import json
import time
import itertools
from sxp1157 import MAXSAT  # Your MAXSAT class

# Configuration
num_experiments = 100  # Number of times to run the algorithm
wcnf_file = "cnf_small.wcnf"  # Update with the correct file path

# Hyperparameter choices
population_sizes = [20, 50]
tournament_sizes = [5, 10]
mutation_rates = [0.1, 0.0005]
crossover_rate = 0.75  # Assuming crossover_rate is fixed

# Generate all 2^3 = 8 combinations
hyperparameter_combinations = list(itertools.product(population_sizes, tournament_sizes, mutation_rates))

def run_experiments(results_file, population_size, tournament_size, mutation_rate, crossover_rate):
    results = []
    
    for i in range(num_experiments):
        print(f"Running experiment {i + 1}/{num_experiments} with Pop: {population_size}, Tour: {tournament_size}, Mut: {mutation_rate}...")
        
        maxsatobj = MAXSAT(wcnf_file, population_size, tournament_size, mutation_rate, crossover_rate)
        best_fitness, best_sol, generation = maxsatobj.runner()
        
        # Store the best fitness from this run
        # best_fitness = max(maxsatobj.check_fitness(ind) for ind in maxsatobj.assignment_list)
        results.append({"run": i + 1, "best_fitness": best_fitness})
        
        # Save after each run (append mode to avoid loss if interrupted)
        with open(results_file, "w") as f:
            json.dump(results, f, indent=4)

    print(f"All experiments completed for {results_file}!\n")


if __name__ == "__main__":
    for pop_size, tour_size, mut_rate in hyperparameter_combinations:
        # Create a unique results filename for each config
        results_file = f"results_pop{pop_size}_tour{tour_size}_mut{mut_rate}.json"
        
        # Run experiments for this specific config
        run_experiments(results_file, pop_size, tour_size, mut_rate, crossover_rate)