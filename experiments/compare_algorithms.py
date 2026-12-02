import time

from evoroute import config
from evoroute.core.world import World
from evoroute.visualisation.environment import Environment

from evoroute.algorithms.baseline import BaselineGA
from evoroute.algorithms.elitist import ElitistGA
from evoroute.algorithms.fitness_scaling import FitnessScalingGA
from evoroute.algorithms.elitist_fitness_scaling import (
    ElitistFitnessScalingGA
)

def main():
    world = World()

    baseline_world = world.get_cities()
    elitist_world = world.get_cities()
    fitness_scaling_world = world.get_cities()
    elitist_fitness_scaling_world = world.get_cities()
      
    print("#########################################################")
    print()
    print("Travelling Salesman Problem Genetic Algorithm Experiments")
    print()
    print("#########################################################")
    print()

    # Run the GA
    while True:
        print()
        print("Would you like the default settings?")
        print("Yes or No")
        user_choice = input("- ")

        if user_choice.lower() == "yes":
            break
        elif user_choice.lower() == "no":
            print()
            print("Algorithm Config Settings")
            print()

            while True:
                print("How many cities would you like?")
                print("(You can choose any number or simply type 'default' which is 8)")
                cities_input = input("- ")

                if cities_input.lower() == "default":
                    break
                elif int(cities_input) % 1 == 0:
                    config.NUMBER_OF_CITIES = int(cities_input)
                    break
                else:
                    print()
                    print("That is not an option")
                    print("Please try again!")
            
            while True:
                print()
                print("What is the population size?")
                print("(You can choose any number or simply type 'default' which is 30)")
                population_input = input("- ")

                if population_input.lower() == "default":
                    break
                elif int(population_input) % 1 == 0:
                    config.POPULATION_SIZE = int(population_input)
                    break
                else:
                    print()
                    print("That is not an option")
                    print("Please try again!")
            
            while True:
                print()
                print("What is the crossover rate?")
                print("(You can choose any number or simply type 'default' which is 0.2 (20%))")
                crossover_rate_input = input("- ")

                if crossover_rate_input.lower() == "default":
                    break
                elif float(crossover_rate_input) > 1:
                    print()
                    print("That number is too big!")
                    print("Please try again!")
                elif float(crossover_rate_input) % float(crossover_rate_input) == 0:
                    config.CROSSOVER_RATE = float(crossover_rate_input)
                    break
                else:
                    print()
                    print("That is not an option")
                    print("Please try again!")
            
            while True:
                print()
                print("What is the mutation rate?")
                print("(You can choose any number or simply type 'default' which is 0.05 (5%))")
                mutation_rate_input = input("- ")

                if mutation_rate_input.lower() == "default":
                    break
                elif float(mutation_rate_input) > 1:
                    print()
                    print("That number is too big!")
                    print("Please try again!")
                elif float(mutation_rate_input) % float(mutation_rate_input) == 0:
                    config.MUTATION_RATE = float(mutation_rate_input)
                    break
                else:
                    print()
                    print("That is not an option")
                    print("Please try again!")
            
            while True:
                print()
                print("Which selection method would you like?")
                print("- Default (tournament)")
                print("- Elitist")
                selection_input = input("- ")

                if selection_input.lower() == "default" or selection_input.lower() == "tournament":
                    break
                elif selection_input.lower() == "elitist":
                    config.SELECTION_METHOD = "elitist"
                    break
                else:
                    print()
                    print("That is not an option")
                    print("Please try again!")
                
            while True:
                print()
                print("Which crossover method would you like?")
                print("- Default (single point)")
                crossover_input = input("- ")

                if crossover_input.lower() == "default" or crossover_input.lower() == "single point":
                    break
                else:
                    print()
                    print("That is not an option")
                    print("Please try again!")

            while True:
                print()
                print("Which mutation method would you like?")
                print("- Default (simple)")
                mutation_input = input("- ")

                if mutation_input.lower() == "default" or mutation_input.lower() == "simple":
                    break
                else:
                    print()
                    print("That is not an option")
                    print("Please try again!") 
            
            while True:
                print()
                print("Which search method would you like?")
                print("- Default (a star)")
                search_input = input("- ")

                if search_input.lower() == "default" or search_input.lower() == "tournament":
                    break
                else:
                    print()
                    print("That is not an option")
                    print("Please try again!")
        
        else:
            print()
            print("That is not an option")
            print("Please try again!")

    #Baseline GA
    print()
    print("---------------------------------------------------------")
    print()
    print("Baseline GA")
    print()
    print("---------------------------------------------------------")

    world.update_world(baseline_world)
    
    display = Environment(world, "world -- cities in random order")
    baseline_ga = BaselineGA(world)

    solution, fitness = baseline_ga.run_GA()
    
    # show cities in the order provided by the GA
    world.update_world(solution)
    print("Locations to visit: ", solution, " Fitness:", fitness)
    display_solution = Environment(world, "Baseline")
    
    #Elitist GA
    print()
    print("---------------------------------------------------------")
    print()
    print("Elitist GA")
    print()
    print("---------------------------------------------------------")

    world.update_world(elitist_world)

    config.GA_SELECTION = "elitist"
    elitist_ga = ElitistGA(world)

    solution, fitness = elitist_ga.run_GA()
    
    # show cities in the order provided by the GA
    world.update_world(solution)
    print("Locations to visit: ", solution, " Fitness:", fitness)
    display_solution = Environment(world, "Elitist")

    #Fitness Scaling GA
    print()
    print("---------------------------------------------------------")
    print()
    print("Fitness Scaling GA")
    print()
    print("---------------------------------------------------------")

    world.update_world(fitness_scaling_world)

    config.GA_SELECTION = "fitness scaling"
    fitness_scaling_ga = FitnessScalingGA(world)

    solution, fitness = fitness_scaling_ga.run_GA()
    
    # show cities in the order provided by the GA
    world.update_world(solution)
    print("Locations to visit: ", solution, " Fitness:", fitness)
    display_solution = Environment(world, "Fitness Scaling")

    #Elitist Fitness Scaling GA
    print()
    print("---------------------------------------------------------")
    print()
    print("Elitist Fitness Scaling GA")
    print()
    print("---------------------------------------------------------")

    world.update_world(elitist_fitness_scaling_world)

    config.GA_SELECTION = "elitist fitness scaling"
    elitist_fitness_scaling_ga = ElitistFitnessScalingGA(world)

    solution, fitness = elitist_fitness_scaling_ga.run_GA()
    
    # show cities in the order provided by the GA
    world.update_world(solution)
    print("Locations to visit: ", solution, " Fitness:", fitness)
    display_solution = Environment(world, "Elitist Fitness Scaling")
        

if __name__ == "__main__":
    main()    
    input("Press the Enter key to end program.")