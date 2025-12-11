import random

class CrossoverMethods():
    def single_point_crossover(self, parent_1, parent_2, new_population):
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