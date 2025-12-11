import random
import config

class SelectionMethods():

    def tournament_selection(self):
        random_individuals = random.sample(self.population, 3)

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