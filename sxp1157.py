import numpy as np
import random
import time
import argparse


# INIT FUNCTION ====================================================================================================


class MAXSAT:
    def __init__(self, filename, population_size, tournament_size,  mutation_rate, crossover_rate):
        self.start_time = time.time()
        self.filename = filename
        self.tournament_size = tournament_size
        self.pop_size = population_size
        self.mutation_rate = mutation_rate
        self.crossover_rate = crossover_rate

        self.num_vars = 0
        self.num_clauses =0
        self.weights = 0
        self.clauses = []
        self.assignment_list = []
        

# READING THE FILE ==================================================================================================

    def parse_wdimacs(self):

        with open (self.filename, "r") as f:
            for line in f:
                if line.startswith("c"):
                    continue
                if line.startswith("p wcnf"):
                    _ ,_ , self.num_vars, self.num_clauses, self.weights = line.strip().split()
                    self.num_clauses = int(self.num_clauses)
                    self.num_vars = int(self.num_vars)
                    continue
                parts = list(map(int, line.strip().split()))
                parts.pop(0)
                parts.pop(-1)
                self.clauses.append(parts)
        return self.clauses, self.num_vars, self.num_clauses



# INITIALIZE POPULATION =============================================================================================

    def initial_pop(self):

        for _ in range(self.pop_size):
            self.assignment_list.append([random.randint(0,1) for _ in range(self.num_vars)])

# SATISFACTION CHECKER =============================================================================================

    def sat_check(self, clause, assignment):
 

        # GRAVEYARD FOR MY CPU RESTS HERE 🌺
        # assignment = list(assignment)



        for i in clause:
            if (i < 0 and assignment[abs(i) -1] == 0) or (i>0 and assignment[abs(i) -1] ==1):
                return 1

        return 0

# FITNESS CHECKER ================================================================================================

    def check_fitness(self, assignment):

        count = 0 
        for clause in self.clauses:
            if(self.sat_check(clause, assignment)):
                count+=1
        
        return count
        



# PARENT SELECTION ===============================================================================================

    def select_parents(self):
        
        
        parent_list =[]
        
        for _ in range(0, self.pop_size):

            tournament = np.random.choice(self.pop_size, self.tournament_size,replace=False)

            tourna_fitness_list = self.fitness_list[tournament]

            best_index =  tournament[np.argmax(tourna_fitness_list)]

            parent_list.append(self.assignment_list[best_index])

        return parent_list
    


# UNIFORM CROSSOVER ================================================================================================

    def uniform_crossover(self, parent1, parent2):

        if random.random() <= self.crossover_rate:  

                parent1 = np.array(parent1)
                parent2 = np.array(parent2)

                mask = np.random.rand(len(parent1)) < 0.5  

                child1 = np.where(mask, parent2, parent1)
                child2 = np.where(mask, parent1, parent2)

                return child1.tolist(), child2.tolist()
        return parent1, parent2


# MUTATE FUNCTION ============================================================================================================


    def mutate(self, child):
        return [1 - gene if random.random() < self.mutation_rate else gene for gene in child]


# EVOLVE FUNCTION ===========================================================================================================

    def evolve_population(self):
        self.fitness_list = [self.check_fitness(assignment) for assignment in self.assignment_list]
        self.fitness_list = np.array(self.fitness_list)

        parent_list = self.select_parents()
        new_pop =[] 
        for i in range(0, self.pop_size, 2):
            child1, child2 = self.uniform_crossover(parent_list[i],parent_list[i+1])
            child1 = self.mutate(child1)
            child2 = self.mutate(child2)
            new_pop.extend([child1,child2])
        self.assignment_list = new_pop
        

# ITERATION RUNNER ===========================================================================================================
    def runner(self, generations=100000, time_limit=30):
        self.parse_wdimacs()
        self.initial_pop()

        for gen in range(generations):
            # print("Generation", gen)
            if time.time() - self.start_time > time_limit:
                # print(f"Time limit reached! Stopping at Generation {gen}.")
                break

            self.evolve_population()

        best_index = np.argmax(self.fitness_list)
        best_fitness= self.fitness_list[best_index]
        best_sol = self.assignment_list[best_index]
        # best_fitness = max(self.check_fitness(ind) for ind in self.assignment_list)
        # best_sol = self.assignment_list(np.argmax)
        # print(f"Generation {gen}: Best Fitness = {best_fitness}")
        
        return best_fitness, best_sol, gen




# best_fitness = maxsatobj.runner()
# print("Best fitness:",best_fitness)




def main():
    # Create an ArgumentParser object
    parser = argparse.ArgumentParser(description="Process MAXSAT Problem Arguments")
    
    # Add arguments to the parser
    parser.add_argument('-question', type=int, required=True, help="Question number (1, 2, 3, 4, 5)")
    parser.add_argument('-clause', type=str, required=False, help= "Clause string")
    parser.add_argument('-assignment', type=str, required=False, help="Assignment as a binary string (e.g., 0000)")
    parser.add_argument('-wdimacs', type=str, required=False, help="Assignment as a binary string (e.g., 0000)")
    parser.add_argument('-time_budget', type=int, required=False, help = "Number of gens * Population Size")
    parser.add_argument('-repetitions', type=int, required=False, help = "Number of iterations of the algorithm")
    # Parse the command line arguments
    args = parser.parse_args()
    
    # Access the arguments
    question = args.question
    clause = args.clause
    assignment = args.assignment
    wdimacs = args.wdimacs
    time_budget = args.time_budget
    repetitions = args.repetitions


    # Implement your logic here based on the values
    if question == 1:
        maxsatobj = MAXSAT("cnf_small.wcnf", population_size=20, tournament_size=5, mutation_rate=0.0005, crossover_rate= 0.85)
        parts = list(map(float, clause.strip().split()))
        parts.pop(0)
        parts.pop(-1)
        parts = list(map(int, parts))
        assignment = list(map(int, assignment))
        result = maxsatobj.sat_check(parts,assignment)


        # result = 1 if clause == "0.5 2 1 -3 -4 0" and assignment == "0000" else 0
        print(result)

    elif question == 2:
        ''' Check fitness of a file with assignment'''
        maxobj = MAXSAT(wdimacs, population_size=20, tournament_size= 5, mutation_rate=0.0005, crossover_rate=0.85)
        maxobj.parse_wdimacs()
        assignment = list(map(int,assignment))
        
        fitness_count=maxobj.check_fitness(assignment)

        print(fitness_count)
    

    elif question == 3:
        ''' Input: file, time budget, number of runs '''
        
        for i in range(repetitions):
            maxobj = MAXSAT(wdimacs, population_size=20, tournament_size= 5, mutation_rate=0.0005, crossover_rate=0.85)
            best_fitness, best_sol, generation = maxobj.runner(time_limit=time_budget)
            best_sol = ''.join(map(str, best_sol))
            best_fitness = int(best_fitness)
            print(f"{generation*20}\t{best_fitness}\t{best_sol}")
        ''' 
        Output:     t = runtime which is the multiple of number of gen and pop size
                    nsat = number of clauses satisfied
                    xbest = best solution (Assignment)

                    print all above 5 times (number of runs)
        
        '''

    
    else:
        print("Invalid Input.")

if __name__ == "__main__":
    main() 