import random
from evoroute import config

class SelectionMethods():

    def tournament_selection(self):
        random_individuals = random.sample(self.population, config.TOURNAMENT_SELECTION)

        tournament_fitness = [self.calculate_fitness(i) for i in random_individuals]
        
        for index, value in enumerate(tournament_fitness):
            if index + 2 > len(tournament_fitness):
                if tournament_fitness[index] < tournament_fitness[0]:
                    return tournament_fitness[index]
            else:
                if tournament_fitness[index] < tournament_fitness[index+1]:
                    return random_individuals[index]
                elif tournament_fitness[index+1] < tournament_fitness[index+2]:
                    return random_individuals[index+1]
                else:
                    return random_individuals[index]
                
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

        tournament_fitness = [self.calculate_fitness(i) for i in random_individuals]
        
        for index, value in enumerate(tournament_fitness):
            if index + 2 > len(tournament_fitness):
                if tournament_fitness[index] < tournament_fitness[0]:
                    return tournament_fitness[index]
            else:
                if tournament_fitness[index] < tournament_fitness[index+1]:
                    return random_individuals[index]
                elif tournament_fitness[index+1] < tournament_fitness[index+2]:
                    return random_individuals[index+1]
                else:
                    return random_individuals[index]
    
    def elite_individuals_selection_elitist(self, elite_fitnesses, elite_individuals):

        elite_fitnesses_selection = [self.calculate_fitness(i) for i in self.population]

        sorted_elite_fitnesses = sorted(elite_fitnesses_selection)
        
        for _ in range(config.NUMBER_OF_ELITE_INDIVIDUALS):
            unsorted_index = elite_fitnesses_selection.index(sorted_elite_fitnesses[0])
            elite_fitnesses.append(elite_fitnesses_selection[unsorted_index])
            elite_individuals.append(self.population[unsorted_index])
            sorted_elite_fitnesses.pop(0)
        
        return elite_individuals, elite_fitnesses
    
    def elite_parents_selection(self):
        elite_fitnesses = []
        elite_individuals = []
        
        elite_fitnesses_selection = [self.calculate_fitness(i) for i in self.population]

        sorted_elite_fitnesses = sorted(elite_fitnesses_selection)
        
        for _ in range(2):
            unsorted_index = elite_fitnesses_selection.index(sorted_elite_fitnesses[0])
            elite_fitnesses.append(elite_fitnesses_selection[unsorted_index])
            elite_individuals.append(self.population[unsorted_index])
            sorted_elite_fitnesses.pop(0)
        
        return elite_individuals