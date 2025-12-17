""" abstractGA.py

  The abstract GA.  
  You may want to modify this file when gathering experimental data to produce your results tables and plots.

  Written by: Helen Harman
  Last Modified: 18/08/25
"""

from abc import ABC, abstractmethod
from scipy import stats
import random
import statistics as stat
import csv

import config

""" A class that contains some common GA methods and attributes. """
class AbstractGA(ABC):
    
    def __init__(self, world):
        # The world object contains the list of cities that the agent needs to visit
        self.world = world
        
        # create class attributes:        
        self.population = []                 
        self.fitnesses = []   # the fitness of each individual in the population (in the same order)     
        self.best_fitness = -1
        self.best_individual = None        
        self.number_of_generations = 0
        
    """ Returns the best individual found and the fitness of that individual
       1. reset the GA attributes, 
       2. create the initial population, 
       3. run the GA until the stopping criteria is met and 
       4. return the best found solution 
    """
    def run_GA(self):
        # reset fitness
        self.fitnesses = []
        self.best_fitness = -1
        self.best_individual = None
        
        # initialise population and calulate the fitness 
        self.initialise_population()
        if config.GA_SELECTION == 'fitness scaling' or config.GA_SELECTION == "elitist fitness scaling":
            self.calculate_fitness_scaling_of_population()
        else:      
            self.calculate_fitness_of_population()     
        self.number_of_generations = 1 # initial population = 1st generation

        if config.GA_SELECTION == "baseline":
            with open('CSV_Files/baseline_results.csv', 'w') as file:
                csv_writer = csv.writer(file)
                csv_writer.writerow(["Generation Number", "Best Fitness", "Worst Fitness", "Mean", "Median", "Mode", "Range", "Interquartile Range", "Variance", "Standard Deviation", "Skewness", "Kurtosis"])
                csv_writer.writerow([f"{self.number_of_generations}",
                                    f"{self.best_fitness}",
                                    f"{max(self.fitnesses)}",
                                    f"{stat.mean(self.fitnesses):.2f}",
                                    f"{stat.median(self.fitnesses):.2f}",
                                    f"{stat.mode(self.fitnesses):.2f}",
                                    f"{max(self.fitnesses)-min(self.fitnesses):.2f}",
                                    f"{stats.iqr(self.fitnesses):.2f}",
                                    f"{stat.pvariance(self.fitnesses):.2f}",
                                    f"{stat.pstdev(self.fitnesses):.2f}",
                                    f"{stats.skew(self.fitnesses):.2f}",
                                    f"{stats.kurtosis(self.fitnesses):.2f}"])
        elif config.GA_SELECTION == "elitist":
            with open('CSV_Files/elitist_results.csv', 'w') as file:
                csv_writer = csv.writer(file)
                csv_writer.writerow(["Generation Number", "Best Fitness", "Worst Fitness", "Mean", "Median", "Mode", "Range", "Interquartile Range", "Variance", "Standard Deviation", "Skewness", "Kurtosis"])
                csv_writer.writerow([f"{self.number_of_generations}",
                                    f"{self.best_fitness}",
                                    f"{max(self.fitnesses)}",
                                    f"{stat.mean(self.fitnesses):.2f}",
                                    f"{stat.median(self.fitnesses):.2f}",
                                    f"{stat.mode(self.fitnesses):.2f}",
                                    f"{max(self.fitnesses)-min(self.fitnesses):.2f}",
                                    f"{stats.iqr(self.fitnesses):.2f}",
                                    f"{stat.pvariance(self.fitnesses):.2f}",
                                    f"{stat.pstdev(self.fitnesses):.2f}",
                                    f"{stats.skew(self.fitnesses):.2f}",
                                    f"{stats.kurtosis(self.fitnesses):.2f}"])
        elif config.GA_SELECTION == "fitness scaling":
            self.calculate_fitness_of_population()
            with open('CSV_Files/fitness_scaling_results.csv', 'w') as file:
                csv_writer = csv.writer(file)
                csv_writer.writerow(["Generation Number", "Best Fitness", "Worst Fitness", "Mean", "Median", "Mode", "Range", "Interquartile Range", "Variance", "Standard Deviation", "Skewness", "Kurtosis"])
                csv_writer.writerow([f"{self.number_of_generations}",
                                    f"{self.best_fitness}",
                                    f"{max(self.fitnesses)}",
                                    f"{stat.mean(self.fitnesses):.2f}",
                                    f"{stat.median(self.fitnesses):.2f}",
                                    f"{stat.mode(self.fitnesses):.2f}",
                                    f"{max(self.fitnesses)-min(self.fitnesses):.2f}",
                                    f"{stats.iqr(self.fitnesses):.2f}",
                                    f"{stat.pvariance(self.fitnesses):.2f}",
                                    f"{stat.pstdev(self.fitnesses):.2f}",
                                    f"{stats.skew(self.fitnesses):.2f}",
                                    f"{stats.kurtosis(self.fitnesses):.2f}"])
        elif config.GA_SELECTION == "elitist fitness scaling":
            with open('CSV_Files/elitist_fitness_scaling_results.csv', 'w') as file:
                csv_writer = csv.writer(file)
                csv_writer.writerow(["Generation Number", "Best Fitness", "Worst Fitness", "Mean", "Median", "Mode", "Range", "Interquartile Range", "Variance", "Standard Deviation", "Skewness", "Kurtosis"])
                csv_writer.writerow([f"{self.number_of_generations}",
                                    f"{self.best_fitness}",
                                    f"{max(self.fitnesses)}",
                                    f"{stat.mean(self.fitnesses):.2f}",
                                    f"{stat.median(self.fitnesses):.2f}",
                                    f"{stat.mode(self.fitnesses):.2f}",
                                    f"{max(self.fitnesses)-min(self.fitnesses):.2f}",
                                    f"{stats.iqr(self.fitnesses):.2f}",
                                    f"{stat.pvariance(self.fitnesses):.2f}",
                                    f"{stat.pstdev(self.fitnesses):.2f}",
                                    f"{stats.skew(self.fitnesses):.2f}",
                                    f"{stats.kurtosis(self.fitnesses):.2f}"])

        # Run GA until stopping criteria is met (e.g. number of generations reached) -- you could experiment with alternative stopping criteria
        while not self.finished():
            self.produce_new_generation()  
            self.number_of_generations = self.number_of_generations + 1
            self.calculate_fitness_of_population()

            print("---------------------------------------------------------")
            print()          
            print(f"Generation Number: {self.number_of_generations}")
            print(f"Best Fitness: {self.best_fitness}")
            print(f"Worst Fitness: {max(self.fitnesses)}")
            print()
            print("---------------------------------------------------------")
            print("Statistics:")
            print()
            print(f"Generation Mean: {stat.mean(self.fitnesses):.2f}")
            print(f"Generation Median: {stat.median(self.fitnesses):.2f}")
            print(f"Generation Mode: {stat.mode(self.fitnesses):.2f}")
            print(f"Generation Range: {max(self.fitnesses)-min(self.fitnesses):.2f}")
            print(f"Generation Interquartile Range: {stats.iqr(self.fitnesses):.2f}")
            print(f"Generation Variance: {stat.pvariance(self.fitnesses):.2f}")
            print(f"Generation Standard Deviation: {stat.pstdev(self.fitnesses):.2f}")
            print(f"Generation Skewness: {stats.skew(self.fitnesses):.2f}")
            print(f"Generation Kurtosis: {stats.kurtosis(self.fitnesses):.2f}")
            print()
            print("---------------------------------------------------------")

            if config.GA_SELECTION == "baseline":
                with open('CSV_Files/baseline_results.csv', 'a') as file:
                    csv_writer = csv.writer(file)
                    csv_writer.writerow([f"{self.number_of_generations}",
                                         f"{self.best_fitness}",
                                         f"{max(self.fitnesses)}",
                                         f"{stat.mean(self.fitnesses):.2f}",
                                         f"{stat.median(self.fitnesses):.2f}",
                                         f"{stat.mode(self.fitnesses):.2f}",
                                         f"{max(self.fitnesses)-min(self.fitnesses):.2f}",
                                         f"{stats.iqr(self.fitnesses):.2f}",
                                         f"{stat.pvariance(self.fitnesses):.2f}",
                                         f"{stat.pstdev(self.fitnesses):.2f}",
                                         f"{stats.skew(self.fitnesses):.2f}",
                                         f"{stats.kurtosis(self.fitnesses):.2f}"])
            elif config.GA_SELECTION == "elitist":
                with open('CSV_Files/elitist_results.csv', 'a') as file:
                    csv_writer = csv.writer(file)
                    csv_writer.writerow([f"{self.number_of_generations}",
                                         f"{self.best_fitness}",
                                         f"{max(self.fitnesses)}",
                                         f"{stat.mean(self.fitnesses):.2f}",
                                         f"{stat.median(self.fitnesses):.2f}",
                                         f"{stat.mode(self.fitnesses):.2f}",
                                         f"{max(self.fitnesses)-min(self.fitnesses):.2f}",
                                         f"{stats.iqr(self.fitnesses):.2f}",
                                         f"{stat.pvariance(self.fitnesses):.2f}",
                                         f"{stat.pstdev(self.fitnesses):.2f}",
                                         f"{stats.skew(self.fitnesses):.2f}",
                                         f"{stats.kurtosis(self.fitnesses):.2f}"])
            elif config.GA_SELECTION == "fitness scaling":
                self.calculate_fitness_of_population()
                with open('CSV_Files/fitness_scaling_results.csv', 'a') as file:
                    csv_writer = csv.writer(file)
                    csv_writer.writerow([f"{self.number_of_generations}",
                                        f"{self.best_fitness}",
                                        f"{max(self.fitnesses)}",
                                        f"{stat.mean(self.fitnesses):.2f}",
                                        f"{stat.median(self.fitnesses):.2f}",
                                        f"{stat.mode(self.fitnesses):.2f}",
                                        f"{max(self.fitnesses)-min(self.fitnesses):.2f}",
                                        f"{stats.iqr(self.fitnesses):.2f}",
                                        f"{stat.pvariance(self.fitnesses):.2f}",
                                        f"{stat.pstdev(self.fitnesses):.2f}",
                                        f"{stats.skew(self.fitnesses):.2f}",
                                        f"{stats.kurtosis(self.fitnesses):.2f}"])
            elif config.GA_SELECTION == "elitist fitness scaling":
                with open('CSV_Files/elitist_fitness_scaling_results.csv', 'a') as file:
                    csv_writer = csv.writer(file)
                    csv_writer.writerow([f"{self.number_of_generations}",
                                        f"{self.best_fitness}",
                                        f"{max(self.fitnesses)}",
                                        f"{stat.mean(self.fitnesses):.2f}",
                                        f"{stat.median(self.fitnesses):.2f}",
                                        f"{stat.mode(self.fitnesses):.2f}",
                                        f"{max(self.fitnesses)-min(self.fitnesses):.2f}",
                                        f"{stats.iqr(self.fitnesses):.2f}",
                                        f"{stat.pvariance(self.fitnesses):.2f}",
                                        f"{stat.pstdev(self.fitnesses):.2f}",
                                        f"{stats.skew(self.fitnesses):.2f}",
                                        f"{stats.kurtosis(self.fitnesses):.2f}"])
                    
        # return the best discovered solution and its fitness
        return (self.convert_chromosome_to_city_list(self.best_individual), self.best_fitness) 
        
        
    """ Creates the initial population by placing the cities in random orders. """
    def initialise_population(self):
        self.population = []
        for _ in range(config.POPULATION_SIZE):
            # get a copy of the list of cities        
            cities = self.world.get_cities().copy()
            
            # place cities in a random order
            random.shuffle(cities)
            
            # to implement the representation described in the brief, this conversion method does nothing 
            #   but you could experiment with other representations
            chromosome = self.convert_city_list_to_chromosome(cities)
            
            # append to population
            self.population.append( chromosome )    
                            
   
    """ Loops through each individual in the population and calculates its fitness.
        Stores the best individual within the best_individual attribute. 
       You will need to implement self.calculate_fitness(...) within BaselineGA.
    """      
    def calculate_fitness_of_population(self):
        self.fitnesses = [self.calculate_fitness(i) for i in self.population]
        
        # check for new best solution		
        for i in range(len(self.population)):
            if ((self.best_individual == None) or (self.fitnesses[i] < self.best_fitness)):
                self.best_fitness = self.fitnesses[i]
                self.best_individual = self.population[i]

    def calculate_fitness_scaling_of_population(self):
        self.fitnesses = [self.calculate_fitness(i) for i in self.population]

        fitness_scaling = self.calculate_fitness_scaling(self.fitnesses)
        best_fitness_scaling = None

        # check for new best solution		
        for i in range(len(self.population)):
            if (best_fitness_scaling == None) or (fitness_scaling[i] < best_fitness_scaling):
                best_fitness_scaling = fitness_scaling[i]
                self.fitnesses = [self.calculate_fitness(i) for i in self.population]
                self.best_fitness = self.fitnesses[i]
                self.best_individual = self.population[i]
    
    #
    # the abstract methods
    #
    
    @abstractmethod 
    def produce_new_generation(self):
        pass
    
    @abstractmethod   
    def finished(self):
        pass
        
    @abstractmethod 
    def convert_city_list_to_chromosome(self, cities): 
        pass
    
    @abstractmethod 
    def convert_chromosome_to_city_list(self, chromosome):
        pass        
    
    # calculate the fitness of a single chromosome 
    @abstractmethod 
    def calculate_fitness(self, chromosome):
        pass

    @abstractmethod
    def calculate_fitness_scaling(self, fitnesses_list):
        pass

    @abstractmethod
    def optimization_search(self, new_population):
        pass
 

# End of abstract GA class