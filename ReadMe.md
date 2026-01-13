# Genetic Algorithm for Maximum Satisfiability Problem (MAXSAT)

## Overview
This project implements a **Genetic Algorithm (GA)** to solve the **Maximum Satisfiability Problem (MAXSAT)** — a classic **NP-hard optimization problem** in computer science.  
The algorithm evolves a population of candidate solutions over multiple generations to find variable assignments that satisfy the maximum number of clauses in a given Boolean formula.

---

## Motivation
This project was developed as part of the **Evolutionary Computation** module at the **University of Birmingham**.  
The goal was to gain hands-on experience with genetic algorithms and understand how various hyperparameters influence the search process and solution quality in combinatorial optimization problems.

---

## Goals
- Implement a genetic algorithm from scratch to solve MAXSAT instances
- Investigate the impact of key GA parameters on performance:
  - Population Size
  - Tournament Size
  - Mutation Rate
  - Crossover Rate
  - Number of Generations
- Compare and analyze results across different parameter configurations
- Visualize convergence behavior and solution quality

---

## Methods / Tools

### Languages & Libraries
- **Python**
- **NumPy** — Efficient numerical operations
- **Matplotlib** — Visualization of results and convergence plots
- **Random** — Stochastic operations for selection, crossover, and mutation

### Algorithms & Techniques
- Genetic Algorithm (GA)
- Binary encoding for candidate solutions
- Tournament selection
- Single-point / Uniform crossover
- Bit-flip mutation
- Elitism (optional)

---

## Results

| Parameter Tuned   | Observation |
|------------------|-------------|
| Population Size  | Larger populations improve diversity but increase computation time |
| Tournament Size  | Higher values increase selection pressure, leading to faster convergence |
| Mutation Rate    | Moderate rates maintain diversity; too high causes random search behavior |
| Crossover Rate   | Higher rates promote exploration of the solution space |

The algorithm successfully finds **near-optimal or optimal solutions** for various MAXSAT benchmark instances, demonstrating the effectiveness of evolutionary approaches for constraint satisfaction problems.
