"""  tsp.py
#
# Displays the initial environment, runs the GA then displays the GA's result.
#
# run this using:
# python3 tsp.py  OR  python tsp.py  
#
# Written by: Helen Harman based on code by Simon Parsons
# Last Modified: 18/08/25
"""

from world import World
from baselineGA  import *
from environment import Environment
from elitistGA import *

import time

def main():
    world = World()
      
    print("#########################################################")
    print()
    print("Travelling Salesman Problem Genetic Algorithm")
    print()
    print("#########################################################")
    print()

    # Run the GA
    while True:
        print("Which Genetic Algorithm would you like to use: ")
        print("- Baseline Genetic Algorithm")
        print("- Elitist Genetic Algorithm")
        print()
        print("---------------------------------------------------------")
        print()
        user_input = input("(Baseline, Elitist) -> ")
        print()
        print("---------------------------------------------------------")

        if user_input.lower() == "baseline":
            break
        elif user_input.lower() == "elitist":
            config.GA_SELECTION = "elitist"
            break
        else:
            print()
            print(f"That is not an option")
            print(f"Please try again!")
    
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

        # show cities in the random order they were created in
        display = Environment(world, "world -- cities in random order")
        ga = BaselineGA(world)
        break

    if config.GA_SELECTION == "baseline":
        display = Environment(world, "world -- cities in random order")
        ga = BaselineGA(world)
    elif config.GA_SELECTION == "elitist":
        display = Environment(world, "world -- cities in random order")
        ga = ElitistGA(world)

    solution, fitness = ga.run_GA()
    
    # show cities in the order provided by the GA
    world.update_world(solution)
    print("Locations to visit: ", solution, " Fitness:", fitness)
    display_solution = Environment(world, "Best individual")
        

if __name__ == "__main__":
    main()    
    input("Press the Enter key to end program.")