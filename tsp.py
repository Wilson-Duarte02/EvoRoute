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
        print()

        if user_input.lower() == "baseline":
            print("---------------------------------------------------------")
            print()
            print("Baseline Description...")
            print()
            print("---------------------------------------------------------")
            print()
            input("Press any key to continue")
            print()
            print("---------------------------------------------------------")

            # show cities in the random order they were created in
            display = Environment(world, "world -- cities in random order")
            ga = BaselineGA(world)
            break
        elif user_input.lower() == "elitist":
            print("---------------------------------------------------------")
            print()
            print("Elitist Description...")
            print()
            print("---------------------------------------------------------")
            print()
            input("Press any key to continue")
            print()
            print("---------------------------------------------------------")

            # show cities in the random order they were created in
            display = Environment(world, "world -- cities in random order")
            ga = ElitistGA(world)
            break
        else:
            print(f"That is not an option")
            print(f"Please try again!")

    solution, fitness = ga.run_GA()
    
    # show cities in the order provided by the GA
    world.update_world(solution)
    print("Locations to visit: ", solution, " Fitness:", fitness)
    display_solution = Environment(world, "Best individual")
        

if __name__ == "__main__":
    main()    
    input("Press the Enter key to end program.")