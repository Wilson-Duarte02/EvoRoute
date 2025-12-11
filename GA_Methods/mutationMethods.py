import random

class MutationMethods():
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