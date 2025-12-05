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
class ElitistGA(AbstractGA):    
        
    """ Creates a new population and returns the best individual found so far.
        EDIT THIS METHOD: you will need to add the code that creates the new population.
        self.population stores the current population 
        self.fitnesses stores the fitness of each member of the population (in the order they appear in self.population). 
    """
    def produce_new_generation(self):
        new_population = []
        elite_fitnesses = []
        elite_individuals = []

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

            elite_individuals, elite_fitnesses = self.elite_individuals_selection(elite_fitnesses, elite_individuals)

            for index, value in enumerate(elite_individuals):
                new_population.append(value)
            
        self.population = new_population

        # calculate the new fitness and return the best individual
        self.calculate_fitness_of_population() # <-- this method is in abstractGA.py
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
                total += self.a_star_search(city.pose, chromosome_cities_list[0].pose)
            else:
                total += self.a_star_search(city.pose, chromosome_cities_list[index + 1].pose)

        return total

        
    def a_star_search(self, start, goal):

        current_cost = 0
        heuristic_estimate = math.dist([start.x, start.y], [goal.x, goal.y])
        estimated_cost_function = current_cost + heuristic_estimate

        current_node = {
            "node_pose": start,
            "current_cost": current_cost,
            "euclidean_cost": heuristic_estimate,
            "cost_function": estimated_cost_function
        }

        frontiers = [current_node]
        explored = []

        while frontiers:

            if current_node["node_pose"] == goal:
                current_cost = current_node["current_cost"]
                return current_cost
            
            explored.append(current_node["node_pose"])
            
            cost_functions = []
            
            for index, node in enumerate(frontiers):
                cost_functions.append(node['cost_function'])
                sorted_cost_functions = sorted(cost_functions)
                min_cost_node = next(filter(lambda x: x["cost_function"] == sorted_cost_functions[0], frontiers), None)
                frontiers.pop(frontiers.index(min_cost_node))
            
            min_cost_node_pose = min_cost_node["node_pose"]
            min_cost_node_heuristic_cost = min_cost_node["euclidean_cost"]

            for actions in self.world.get_actions(min_cost_node_pose):

                neighbor_heuristic_cost = math.dist([actions.x, actions.y], [goal.x, goal.y])
                neighbor_cost_function = (current_cost + 1) + neighbor_heuristic_cost
                
                if actions == goal:
                    return current_cost + 1
                elif neighbor_heuristic_cost <= min_cost_node_heuristic_cost and actions not in explored:
                    
                    current_node.update({"node_pose": actions})
                    current_node.update({"current_cost": current_cost + 1})
                    current_node.update({"euclidean_cost": neighbor_heuristic_cost})
                    current_node.update({"cost_function": neighbor_cost_function})

                    frontiers.append(current_node)

                    current_cost += 1
                    break
                elif actions not in explored:
                    explored.append(actions)
                else:
                    continue
    
    def elite_individuals_selection(self, elite_fitnesses, elite_individuals):

        elite_fitnesses_selection = [self.calculate_fitness(i) for i in self.population]

        sorted_elite_fitnesses = sorted(elite_fitnesses_selection)
        
        for _ in range(config.NUMBER_OF_ELITE_INDIVIDUALS):
            unsorted_index = elite_fitnesses_selection.index(sorted_elite_fitnesses[0])
            elite_fitnesses.append(elite_fitnesses_selection[unsorted_index])
            elite_individuals.append(self.population[unsorted_index])
            sorted_elite_fitnesses.pop(0)
        
        return elite_individuals, elite_fitnesses
    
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