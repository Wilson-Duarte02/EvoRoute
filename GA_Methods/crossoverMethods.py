import random

class CrossoverMethods():
    """
    Method to store all crossover methods used to easily modify them
    without creating error between each GA
    """
    def single_point_crossover(self, parent_1: list, parent_2: list, new_population: list) -> list:
        """
        Performs a single-point crossover with 2 randomly selected parents
        
        :param self: References AbstractGA
        :param parent_1: First parent to reproduce
        :type parent_1: list
        :param parent_2: Second parent to reproduce
        :type parent_2: list
        :param new_population: Existing population where offsprings will be added to
        :type new_population: list
        :return: The new population with the new offsprings
        :rtype: list
        """

        crossover_point: int = random.randint(2, len(parent_1) - 2)

        offspring_1: list = []
        offspring_2: list = []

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