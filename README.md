# EvoRoute

### An Evolutionary Approach to the Travelling Salesman Problem

EvoRoute is a computational optimisation project exploring the application of genetic algorithms to the Travelling Salesman Problem (TSP). The project investigates how evolutionary computation can approximate optimal solutions to complex combinatorial optimisation problems through mechanisms inspired by natural selection.

Alongside implementing a genetic algorithm, EvoRoute aims to experimentally investigate the influence of genetic operators, population dynamics and algorithm hyperparameters on solution quality, computational efficiency and convergence behaviour.

## Project Objectives

- Develop a genetic algorithm for solving the Travelling Salesman Problem.
- Investigate different selection, crossover and mutation strategies.
- Evaluate the influence of population size, mutation rate and crossover probability.
- Analyse algorithm convergence and population diversity.
- Compare solution quality against alternative optimisation approaches.
- Visualise the evolution of candidate solutions across successive generations.

## The Travelling Salesman Problem

The Travelling Salesman Problem is a classical NP-hard combinatorial optimisation problem in which a salesman must visit a collection of cities exactly once before returning to the original city, whilst minimising the total distance travelled.

As the number of cities increases, the number of possible routes grows factorially, making exhaustive search computationally impractical for larger problem instances.

Genetic algorithms provide a heuristic approach to this problem by iteratively evolving a population of candidate solutions towards increasingly favourable routes, without guaranteeing global optimality.

## Methodology

EvoRoute explores the following stages of evolutionary optimisation:

| Stage | Description |
|---|---|
| Population initialisation | Generate an initial population of candidate routes. |
| Fitness evaluation | Evaluate candidate solutions according to their total route distance. |
| Selection | Select individuals for reproduction based on their fitness. |
| Crossover | Combine parent chromosomes to generate new candidate routes. |
| Mutation | Introduce variation to maintain population diversity. |
| Elitism | Preserve high-performing individuals between generations. |
| Termination | Stop evolution once a predefined termination criterion is satisfied. |

### Genetic Operators

The project aims to investigate the following genetic operators:

**Selection**
- Tournament selection
- Roulette wheel selection
- Rank-based selection

**Crossover**
- Order crossover (OX)
- Partially mapped crossover (PMX)
- Cycle crossover (CX)

**Mutation**
- Swap mutation
- Inversion mutation
- Scramble mutation

## Experimental Analysis

Experiments will investigate the relationship between algorithm configuration and optimisation performance.

| Independent variable | Purpose |
|---|---|
| Population size | Investigate the effect of population diversity. |
| Mutation rate | Examine exploration and premature convergence. |
| Crossover probability | Evaluate the influence of recombination. |
| Selection strategy | Compare different selection pressures. |
| Number of cities | Investigate algorithm scalability. |
| Number of generations | Evaluate convergence behaviour. |

### Evaluation Metrics

- Best route distance
- Mean population route distance
- Population diversity
- Convergence rate
- Execution time
- Solution variability across independent runs
- Optimality gap, where a known optimal solution is available

## Technologies

Proposed technologies:

- Python
- NumPy
- Matplotlib
- Pandas
- Pytest
- Jupyter Notebook

## Repository Structure

The proposed repository structure separates algorithm implementations, experiments, visualisations and automated tests.

- `src/` — Core genetic algorithm implementations.
- `experiments/` — Experimental configurations and evaluations.
- `notebooks/` — Exploratory analysis and demonstrations.
- `tests/` — Automated unit tests.
- `data/` — Travelling Salesman Problem datasets.
- `results/` — Experimental results and visualisations.
- `docs/` — Supporting technical documentation.
- `requirements.txt` — Project dependencies.
- `README.md` — Project documentation.
- `LICENSE` — Licensing information.

## Installation and Usage

Installation instructions and usage examples will be provided once the initial implementation is available.

## Results

Experimental results, convergence graphs, route visualisations and comparative performance analyses will be published as the project develops.

## Development Roadmap

- [ ] Implement the Travelling Salesman Problem representation.
- [ ] Develop the initial genetic algorithm.
- [ ] Implement selection operators.
- [ ] Implement crossover operators.
- [ ] Implement mutation operators.
- [ ] Introduce elitism.
- [ ] Develop route visualisation.
- [ ] Implement automated testing.
- [ ] Conduct hyperparameter experiments.
- [ ] Evaluate algorithm scalability.
- [ ] Compare alternative optimisation approaches.
- [ ] Document experimental findings.

## Contributions

EvoRoute is an independently maintained personal research and software development project.

Although the repository is publicly accessible for educational and professional portfolio purposes, external contributions and pull requests are not currently being accepted.

## Licence

Refer to the LICENSE file for information regarding the usage, modification and distribution of this project.
