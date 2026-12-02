import random
from evoroute import config

class SelectionMethods():

    def tournament_selection(self):
        random_individuals = random.sample(self.population, config.TOURNAMENT_SELECTION)

        return min(random_individuals, key=self.calculate_fitness)
                
    def rank_selection_transform_ranking(self, temp_fitnesses_selection):
        final_fitnesses = temp_fitnesses_selection
        rank_individuals = []
        rank = len(temp_fitnesses_selection)
        temp_rank = rank
        sum_rank = 0

        while temp_rank != 0:
            sum_rank += temp_rank
            temp_rank -= 1

        sorted_fitnesses = sorted(temp_fitnesses_selection)

        for _ in range(len(temp_fitnesses_selection)):
            unsorted_index = temp_fitnesses_selection.index(sorted_fitnesses[0])
            final_fitnesses[unsorted_index] = rank / sum_rank
            rank_individuals.append(self.population[unsorted_index])
            sorted_fitnesses.pop(0)
            rank -= 1

        return final_fitnesses
    
    def optimized_tournament_selection(self, new_population):
        random_individuals = random.sample(new_population, config.TOURNAMENT_SELECTION)

        return min(random_individuals, key = self.calculate_fitness)
    
    def elite_individuals_selection_elitist(self, elite_fitnesses, elite_individuals):
        ranked_population = sorted(self.population, key = self.calculate_fitness)

    for individual in ranked_population[:config.NUMBER_OF_ELITE_INDIVIDUALS]:
        elite_individuals.append(individual.copy())
        elite_fitnesses.append(self.calculate_fitness(individual))

    return elite_individuals, elite_fitnesses
    
    def elite_parents_selection(self):
        return sorted(self.population, key = self.calculate_fitness)[:2]