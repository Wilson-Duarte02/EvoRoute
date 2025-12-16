""" BaselineGA.py
#
# Your GA code. 
#
# This is the file you will modify.  
# The code we have added to this file is to allow the application to run -- you will need to edit the code.
#   (You can modify the other files -- if you do so, tell us about you have modified them in your report).
#
# Modified by XXX
# Last Modified: 18/08/25
"""

import random
import statistics as stat
from scipy import stats
import math

from Genetic_Algorithms.abstractGA import AbstractGA
import config
import city

from GA_Methods.searchMethods import SearchMethods as search
from GA_Methods.crossoverMethods import CrossoverMethods as crossover
from GA_Methods.mutationMethods import MutationMethods as mutation
from GA_Methods.selectionMethods import SelectionMethods as selection
           
""" A GA to solve the TSP
    This class extends the AbstractGA class.
"""
class ElitistFitnessScalingGA(AbstractGA):    
        
    """ Creates a new population and returns the best individual found so far.
        EDIT THIS METHOD: you will need to add the code that creates the new population.
        self.population stores the current population 
        self.fitnesses stores the fitness of each member of the population (in the order they appear in self.population). 
    """
    def produce_new_generation(self):
        new_population = []
        elite_fitnesses = []
        elite_individuals = []

        elite_individuals, elite_fitnesses = selection.elite_individuals_selection_elitist(self, elite_fitnesses, elite_individuals)

        for index, value in enumerate(elite_individuals):
            new_population.append(value)

        while len(new_population) < config.POPULATION_SIZE:
            for _ in range(len(self.population)):

                if config.SELECTION_METHOD == "tournament":
                    parent1 = selection.tournament_selection(self)
                    parent2 = selection.tournament_selection(self)
                elif config.SELECTION_METHOD == "elitist":
                    parents = selection.elite_parents_selection(self)
                    parent1 = parents[0]
                    parent2 = parents[1]

                if random.random() < config.CROSSOVER_RATE:
                    new_population = crossover.single_point_crossover(self, parent1, parent2, new_population)
                
                if len(new_population) > 2:
                    random_offspring = random.sample(new_population, 1)
                    if random.random() < config.MUTATION_RATE:
                        new_population.append(mutation.mutation(self, random_offspring))
                    if random.random() < config.OPTIMIZATION_RATE:
                        new_population.append(self.optimization_search(new_population))
        
        config.TRANSFORMATION_CONSTANT += 3 / config.POPULATION_SIZE
        self.population = new_population

        # calculate the new fitness and return the best individual
        self.calculate_fitness_scaling_of_population() # <-- this method is in abstractGA.py
        return (self.best_individual, self.best_fitness)
    
    
    """ Sum the distance between each of the cities 
        EDIT THIS: you will need to add the code that calculates the fitness of a single individual/chromosome
        (Note, the calculate_fitness_of_population() method in AbstractGA loops through the population.)
    """
    def calculate_fitness(self, chromosome):
        chromosome_cities_list = self.convert_chromosome_to_city_list(chromosome)

        total = 0

        for index, city in enumerate(chromosome_cities_list):
            if index + 1 >= len(chromosome_cities_list):
                total += search.a_star_search(self, city.pose, chromosome_cities_list[0].pose)
            else:
                total += search.a_star_search(self, city.pose, chromosome_cities_list[index + 1].pose)

        return total
    
    def calculate_fitness_scaling(self, fitnesses_list):
        fitness_scaling = []
        rank_fitnesses = selection.rank_selection_transform_ranking(self, fitnesses_list)

        for index, value in enumerate(rank_fitnesses):
            fitness_scaling.append((config.POPULATION_SIZE / ((math.e)** config.TRANSFORMATION_CONSTANT) - 1) * ((math.e)** (config.TRANSFORMATION_CONSTANT*value) - 1))


        return fitness_scaling
    
    def optimization_search(self, new_population: list) -> list:
        """
        Performs a small optimization
        
        :param self: Description
        :param new_population: Description
        :type new_population: list
        :return: Description
        :rtype: list
        """

        random_chromosome: list = selection.optimized_tournament_selection(self, new_population)
        random_individual_cities: list = self.convert_chromosome_to_city_list(random_chromosome)
        temp_individual_cities: list = []

        while True:
            random_city_index: int = random.randint(0, len(random_individual_cities) - 1)

            if random_city_index + 1 < len(random_individual_cities):
                initial_search: int = search.a_star_search(self, random_individual_cities[random_city_index].pose, random_individual_cities[random_city_index + 1].pose)
            
            for i in range(random_city_index + 1):
                temp_individual_cities.append(random_individual_cities[i])

            break

        for index, value in enumerate(random_individual_cities):
            if index > random_city_index:
                test_search: int = search.a_star_search(self, random_individual_cities[random_city_index].pose, random_individual_cities[index].pose)

                if test_search < initial_search:
                    optimal_city: city = random_individual_cities[index]

                    temp_individual_cities.append(optimal_city)
                    break
        
        for index, value in enumerate(random_individual_cities):
            if value not in temp_individual_cities:
                temp_individual_cities.append(value)

        optimized_chromosome: list = self.convert_city_list_to_chromosome(temp_individual_cities)
        
        return optimized_chromosome
    
    """ The stopping criteria. When this returns true, the GA will stop producing new generations.
        We have given you one implementation of this -- you could try out other implementations.
    """
    def finished(self):
        return self.number_of_generations >= config.MAX_NUMBER_OF_GENERATIONS
    
    #-------------------
    # The below conversion methods do nothing as are chromosome is just a list of cities; however, 
    #  if you decide to experiment with using a different representation, you may want to edit them.
    #   
    
    """ convert a list of cities to a chromosome that can be used by the GA """
    def convert_city_list_to_chromosome(self, cities):        
        return cities   
        
    """ convert a chromosome into a list of cities that can be used by fitness 
         calculation and be returned at the end.
    """
    def convert_chromosome_to_city_list(self, chromosome):
        return chromosome
    #-------------------
    
          
    
# End of BaselineGA class