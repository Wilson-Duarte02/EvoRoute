import random
from evoroute import config

class SelectionMethods():

    def tournament_selection(self):
        random_individuals = random.sample(self.population, config.TOURNAMENT_SELECTION)

        return min(random_individuals, key=self.calculate_fitness)
                
        def rank_selection_transform_ranking(self, temp_fitnesses_selection):
            n = len(temp_fitnesses_selection)

            if n == 0:
                return []

            ranked_indices = sorted(range(n), key = lambda i: temp_fitnesses_selection[i])

            sum_rank = n * (n + 1) / 2
            final_fitnesses = [0.0] * n

            for position, index in enumerate(ranked_indices):
                rank = n - position
                final_fitnesses[index] = rank / sum_rank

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