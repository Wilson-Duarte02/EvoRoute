import random
from evoroute.core import city

class MutationMethods():
    """
    Method to store all mutation methods used to easily modify them
    without creating error between each GA
    """
    def mutation(self, offspring: list) -> list:
        """
        Simple mutation that is randomly performed to an offspring
        
        :param self: References AbstractGA
        :param offspring: Offspring to be mutated
        :type offspring: list
        :return: Returns the offspring with a changed city sequence
        :rtype: list
        """

        offspring_cities: list = self.convert_chromosome_to_city_list(offspring[0])

        random_cities: city = random.sample(offspring_cities, 2)
        random_cities_index: list = []

        for index, value in enumerate(random_cities):
            random_cities_index.append(offspring_cities.index(value))

        offspring_cities[random_cities_index[0]] = random_cities[1]
        offspring_cities[random_cities_index[1]] = random_cities[0]
        mutated_offspring_chromosome: list = self.convert_city_list_to_chromosome(offspring_cities)

        return mutated_offspring_chromosome