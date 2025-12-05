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

from numpy.random import randint # https://numpy.org/doc/stable/reference/random/generated/numpy.random.randint.html
from numpy.random import rand    # https://numpy.org/doc/stable/reference/random/generated/numpy.random.rand.html
import random
import math

from abstractGA import AbstractGA
import config
           
""" A GA to solve the TSP
    This class extends the AbstractGA class.
"""
class BaselineGA(AbstractGA):    
        
    """ Creates a new population and returns the best individual found so far.
        EDIT THIS METHOD: you will need to add the code that creates the new population.
        self.population stores the current population 
        self.fitnesses stores the fitness of each member of the population (in the order they appear in self.population). 
    """
    def produce_new_generation(self):
        new_population = []

        while len(new_population) < config.POPULATION_SIZE:
            for _ in range(len(self.population)):

                parent1 = self.tournament_selection()
                parent2 = self.tournament_selection()

                if random.random() < config.CROSSOVER_RATE:
                    new_population = self.crossover(parent1, parent2, new_population)
                
                if len(new_population) > 2:
                    random_offspring = random.sample(new_population, 1)
                    if random.random() < config.MUTATION_RATE:
                        new_population.append(self.mutation(random_offspring))
            
        self.population = new_population

        # calculate the new fitness and return the best individual
        self.calculate_fitness_of_population() # <-- this method is in abstractGA.py
        return (self.best_individual, self.best_fitness)
    
    
    """ Sum the distance between each of the cities 
        EDIT THIS: you will need to add the code that calculates the fitness of a single individual/chromosome
        (Note, the calculate_fitness_of_population() method in AbstractGA loops through the population.)
    """
    def calculate_fitness(self, chromosome):    
        cities = self.convert_chromosome_to_city_list(chromosome)   
         
        total = 0

        for index, city in enumerate(cities):
            if index + 1 == len(cities):
                total += city.distance_to(cities[0], self.world)
            else:
                total += city.distance_to(cities[index+1], self.world)
        return total 
    
    def tournament_selection(self):
        random_individuals = random.sample(self.population, 3)

        tournament_fitness = [self.calculate_fitness(i) for i in random_individuals]
        
        for index, value in enumerate(tournament_fitness):
            if index + 2 > len(tournament_fitness):
                if tournament_fitness[index] < tournament_fitness[0]:
                    return tournament_fitness[index]
            else:
                if tournament_fitness[index] < tournament_fitness[index+1]:
                    return random_individuals[index]
                elif tournament_fitness[index+1] < tournament_fitness[index+2]:
                    return random_individuals[index+1]
                else:
                    return random_individuals[index]

    
    def mutation(self, offspring):
        offspring_cities = self.convert_chromosome_to_city_list(offspring[0])

        random_cities = random.sample(offspring_cities, 2)
        random_cities_index = []

        for index, value in enumerate(random_cities):
            random_cities_index.append(offspring_cities.index(value))

        offspring_cities[random_cities_index[0]] = random_cities[1]
        offspring_cities[random_cities_index[1]] = random_cities[0]
        mutated_offspring_chromosome = self.convert_city_list_to_chromosome(offspring_cities)

        return mutated_offspring_chromosome
    
    def crossover(self, parent_1, parent_2, new_population):
        crossover_point = random.randint(2, len(parent_1) - 2)

        offspring_1 = []
        offspring_2 = []

        for i in range(crossover_point):
            offspring_1.append(parent_1[i])
        
        for index, value in enumerate(parent_2):
            if value not in offspring_1:
                offspring_1.append(value)

        for i in range(crossover_point):
            offspring_2.append(parent_2[i])
        
        for index, value in enumerate(parent_1):
            if value not in offspring_2:
                offspring_2.append(value)
        
        new_population.append(offspring_1)
        new_population.append(offspring_2)

        return new_population

           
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