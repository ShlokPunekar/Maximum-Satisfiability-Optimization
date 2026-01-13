# import numpy as np
# import random
# import time
# import argparse


# # INIT FUNCTION ====================================================================================================


# class MAXSAT:
#     def __init__(self, filename):
#         self.start_time = time.time()
#         self.filename = filename
#         self.num_vars = 0
#         self.num_clauses =0
#         self.weights = 0
#         self.clauses = []
#         self.assignment_list = []
        

# # READING THE FILE ==================================================================================================

#     def parse_wdimacs(self):

#         with open (self.filename, "r") as f:
#             for line in f:
#                 if line.startswith("c"):
#                     continue
#                 if line.startswith("p wcnf"):
#                     _ ,_ , self.num_vars, self.num_clauses, self.weights = line.strip().split()
#                     self.num_clauses = int(self.num_clauses)
#                     self.num_vars = int(self.num_vars)
#                     continue
#                 parts = list(map(int, line.strip().split()))
#                 parts.pop(0)
#                 parts.pop(-1)
#                 self.clauses.append(parts)
#         print("file read")
#         return self.clauses, self.num_vars, self.num_clauses



# # INITIALIZE POPULATION =============================================================================================

#     def initial_pop(self, pop_size):
#         self.pop_size = pop_size
#         self.assignment_list = np.random.randint(2, size= (pop_size,self.num_vars))
#         print("Population initialized")
#         self.fitness_list = [self.check_fitness(ind) for ind in self.assignment_list]
#         self.fitness_list = np.array(self.fitness_list)
#         print("fitness calculated")

#         # this list will store the fitness values of all assignments IN THEIR ORDER (not sorted)

# # SATISFACTION CHECKER =============================================================================================

#     def sat_check(self, clause, assignment):
#         clause = np.array(clause)
#         assignment = np.array(assignment)
#         print("running sat_check")
#         abs_clause = np.abs(clause) - 1  # Convert to zero-based indices
#         clause_values = assignment[abs_clause]  # Extract values of the corresponding variables
        
#         # Evaluate satisfiability
#         return np.any((clause < 0) & (clause_values == 0)) or np.any((clause > 0) & (clause_values == 1))
            
        
#         # # print(f'Assignment {assignment}, clause {clause}')
#         # assignment = list(assignment)

#         # for i in clause:
#         #     # print(f'Sat check {i}')
#         #     if (i < 0 and assignment[abs(i) -1] == 0) or (i>0 and assignment[abs(i) -1] ==1):
#         #         return 1

#         # return 0

# # FITNESS CHECKER ================================================================================================

#     def check_fitness(self, assignment):
#         # count = 0 
#         # for clause in self.clauses:
#         #     if(self.sat_check(clause, assignment)):
#         #         count+=1
#         # return count
#         # print("running fitnesscheck")
#         assignment = np.array(assignment)  # Convert to numpy array for efficiency
#         return sum(self.sat_check(clause, assignment) for clause in self.clauses)


# # PARENT SELECTION ===============================================================================================

#     def select_parents(self, tournament_size =5):
        
#         parent_list =[]
        
#         for _ in range(0, self.pop_size):
#             print("selecting parents", _)
#             # Pick 'tournament_size' random assignments
#             tournament = np.random.choice(self.pop_size, tournament_size,replace=False)

#             tourna_fitness_list = self.fitness_list[tournament]
#             # print("List", tourna_fitness_list)
#             best_index =  tournament[np.argmax(tourna_fitness_list)]

#             parent_list.append(self.assignment_list[best_index])
            
#         print("Fitness list:",self.fitness_list)
#         return parent_list
    


# # UNIFORM CROSSOVER ================================================================================================

#     def uniform_crossover(self, parent1, parent2, crossover_rate=0.85):

#         if random.random() <= crossover_rate:  
#                 # Convert parents to numpy arrays for efficient vectorized operations
#                 parent1 = np.array(parent1)
#                 parent2 = np.array(parent2)

#                 # Generate a random mask (50% probability for each gene to be swapped)
#                 mask = np.random.rand(len(parent1)) < 0.5  

#                 # Swap genes based on the mask
#                 child1 = np.where(mask, parent2, parent1)
#                 child2 = np.where(mask, parent1, parent2)

#                 return child1.tolist(), child2.tolist()

#         return parent1, parent2


#         # if random.random()<= crossover_rate:      
#         #     # Convert parents to numpy arrays for efficient operations
#         #     parent1 = np.array(parent1)
#         #     parent2 = np.array(parent2)

#         #     # Select a random crossover point
#         #     crossover_point = np.random.randint(1, len(parent1))

#         #     # Create children by swapping parts of the parents
#         #     child1 = np.concatenate((parent1[:crossover_point], parent2[crossover_point:]))
#         #     child2 = np.concatenate((parent2[:crossover_point], parent1[crossover_point:]))

#         #     return child1.tolist(), child2.tolist()        
#         # return parent1, parent2


# # MUTATE FUNCTION ============================================================================================================


#     def mutate(self, child, mutation_rate=0.005):
#         return [1 - gene if random.random() < mutation_rate else gene for gene in child]


# # EVOLVE FUNCTION ===========================================================================================================

#     def evolve_population(self):

#         # LOADS OF SEX METHOD
#         # parent 1 and parent 2 make alot of babies uptil pop_size
#         parent_list = self.select_parents()
#         new_pop =[] 
#         for i in range(0, self.pop_size, 2):
#             print("evolving", i)
#             child1, child2 = self.uniform_crossover(parent_list[i],parent_list[i+1])
#             child1 = self.mutate(child1)
#             child2 = self.mutate(child2)
#             new_pop.extend([child1,child2])
#         self.assignment_list = new_pop

#         self.fitness_list = [self.check_fitness(assignment) for assignment in self.assignment_list]
#         self.fitness_list = np.array(self.fitness_list)

# # ITERATION RUNNER ===========================================================================================================
#     def runner(self, generations=100000, time_limit=60):
#         self.parse_wdimacs()
#         self.initial_pop(pop_size=20)

#         for gen in range(generations):

#             if time.time() - self.start_time > time_limit:
#                 print(f"Time limit reached! Stopping at Generation {gen}.")
#                 break

#             # Sort population by fitness in descending order
#             sorted_indices = np.argsort(self.fitness_list)[::-1]  # Get indices sorted by fitness (highest first)
            
#             # Select top 3 fittest individuals (elitism parents)
#             elitism_parents = [self.assignment_list[i] for i in sorted_indices[:3]]
            
#             # Store elitism parents before evolution
#             # print("Elitism Parents (Before Evolution):", elitism_parents)
            
#             self.evolve_population()


#             # Sort new population by fitness (ascending order to find worst 3)
#             sorted_indices = np.argsort(self.fitness_list)  # Lowest fitness first
            
#             # Replace the worst 3 individuals with the elite parents
#             for i in range(3):
#                 self.assignment_list[sorted_indices[i]] = elitism_parents[i]
            
#             # Recalculate fitness after replacing worst individuals
           
#             # self.fitness_list = np.array([self.check_fitness(ind) for ind in self.assignment_list])

#             print("Generation", gen)
            
#             # best_fitness = self.check_fitness(self.assignment_list[-1])
#             # print(f"Generation {gen + 1}: Best Fitness = {best_fitness}")
#         best_fitness = max(self.fitness_list)
#         print(f"Generation {gen}: Best Fitness = {best_fitness}")


# maxsatobj = MAXSAT("protein_small.wcnf")

# maxsatobj.runner()
























# # def main():
# #     # Create an ArgumentParser object
# #     parser = argparse.ArgumentParser(description="Process MAXSAT Problem Arguments")
    
# #     # Add arguments to the parser
# #     parser.add_argument('-question', type=int, required=True, help="Question number (1, 2, 3, 4, 5)")
# #     parser.add_argument('-clause', type=str, required=True, help= "Clause string")
# #     parser.add_argument('-assignment', type=str, required=True, help="Assignment as a binary string (e.g., 0000)")

# #     # Parse the command line arguments
# #     args = parser.parse_args()
    
# #     # Access the arguments
# #     question = args.question
# #     clause = args.clause
# #     assignment = args.assignment
    
# #     # For the sake of the example, print the parsed values
# #     print(f"Question: {question}")
# #     print(f"Clause: {clause}")
# #     print(f"Assignment: {assignment}")

        
# #     # Implement your logic here based on the values
# #     if question == 1:
# #         # Add your logic for question 1 here
# #         result = maxsatobj.sat_check(clause,assignment)
# #         # result = 1 if clause == "0.5 2 1 -3 -4 0" and assignment == "0000" else 0
# #         print(result)
# #     else:
# #         # Handle other questions if needed
# #         pass


# # if __name__ == "__main__":
# #     main()













































