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
class BaselineGA(AbstractGA):    
        
    """
    Standard Genetic Algorithm

    Maintains a population of candidate solutions,
    each as string of genes. This algorithm iteratively
    evolves the population by applying genetic operators
    such as selection, crossover, and mutation.

    - Standard Selection: Tournament Selection
    - Standard Crossover: One Point Crossover
    - Standard Mutation: Swap Mutation
    """

    def produce_new_generation(self) -> tuple[list, int]:
        """
        Produces new generation using old population.

        Produces a new population after performing crossover or mutation
        using parents from the old population.
        
        :param self: References the class abstract GA
        :return: A tuple of the best indvidual and its fitness found in the new population
        :rtype: tuple[list, int]
        """
        new_population: list = []

        while len(new_population) < config.POPULATION_SIZE:
            for _ in range(len(self.population)):
                
                #Parent selection process
                if config.SELECTION_METHOD == "tournament":
                    parent1: list = selection.tournament_selection(self)
                    parent2: list = selection.tournament_selection(self)
                elif config.SELECTION_METHOD == "elitist":
                    parents: list = selection.elite_parents_selection(self)
                    parent1: list = parents[0]
                    parent2: list = parents[1]

                #Randomly performs crossover
                if random.random() < config.CROSSOVER_RATE:
                    offsprings: list = crossover.single_point_crossover(self, parent1, parent2, new_population)
                
                if len(new_population) > 2:
                    random_offspring: list = random.sample(offsprings, 1)
                    if random.random() < config.MUTATION_RATE:
                        new_population.append(mutation.mutation(self, random_offspring))
                    if random.random() < config.OPTIMIZATION_RATE:
                        new_population.append(self.optimization_search(new_population))     #finds a random individual to optimize
            
        self.population = new_population

        # calculate the new fitness and return the best individual
        self.calculate_fitness_of_population()
        return (self.best_individual, self.best_fitness)
    
    def calculate_fitness(self, chromosome: list) -> int:
        """
        Calculates the fitness of a certain selected individual.

        Calculates the distance between each city using
        a search algorithm that uses pathfinding in a grid
        
        :param self: References the class abstract GA
        :param chromosome: The individual whose fitness is to be calculated 
        :type chromosome: list
        :return: The total distance in the individual
        :rtype: int
        """

        chromosome_cities_list: list = self.convert_chromosome_to_city_list(chromosome)

        total: int = 0

        for index, city in enumerate(chromosome_cities_list):
            if index + 1 >= len(chromosome_cities_list):
                total += search.a_star_search(self, city.pose, chromosome_cities_list[0].pose)
            else:
                total += search.a_star_search(self, city.pose, chromosome_cities_list[index + 1].pose)

        return total
    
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

    def calculate_fitness_scaling(self, fitnesses_list):
        pass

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