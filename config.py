""" config.py
#
# Configuration information for the World. These are elements
# to play with as you develop your solution.
#
# Written by: Simon Parsons
# Modified by: Helen Harman
# Last Modified: 25/08/25
"""

import random


# Dimensions in terms of the numbers of rows and columns
WORLD_WIDTH = 40
WORLD_HEIGHT = 20

# number of cites 
NUMBER_OF_CITIES = 8

# when performing path planning to calculate fitness,
#  you may want to add some random walls to the environment by increasing this value:
NUMBER_OF_WALLS = 0

# GA parameters
POPULATION_SIZE = 30
CROSSOVER_RATE = 0.2
MUTATION_RATE = 0.05
OPTIMIZATION_RATE = 0.35
TOURNAMENT_SELECTION = 3
RANK_SELECTION = 5
TRANSFORMATION_CONSTANT = 3 / POPULATION_SIZE

MAX_NUMBER_OF_GENERATIONS = 20

#Number of Elite (best fitness) individuals
NUMBER_OF_ELITE_INDIVIDUALS = 3

#GA Method Selections
GA_SELECTION = "baseline"
SELECTION_METHOD = "tournament"
CROSSOVER_METHOD = "single point"
MUTATION_METHOD = "mutation"
SEARCH_METHOD = "a star"
