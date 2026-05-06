from knight import Knight
import random

class Population():
    def __init__(self, population_size=50):
        self.population_size = population_size
        self.nb_generations = 1
        self.knights = [Knight() for _ in range(population_size)]


    def evaluate(self):
        best_fitness = 0
        best_knight = None

        for knight in self.knights:
            knight.evaluate_fitness()
            if knight.fitness > best_fitness:
                best_fitness = knight.fitness
                best_knight = knight
        
        return best_knight, best_fitness
    

    def tournament_selection(self, size=3):
        # randomly sample knights from the population
        tournament_knights = random.sample(self.knights, size)

        # sort them by fitness in descending order
        tournament_knights.sort(key=lambda knight: knight.fitness, reverse=True)

        return tournament_knights[0], tournament_knights[1]
    

    def create_new_generation(self):
        knights_new = []

        while len(knights_new) < self.population_size:
            parent1, parent2 = self.tournament_selection(size=3)

            offspring1, offspring2 = parent1.chromosome.crossover(parent2.chromosome)

            offspring1.mutation()
            offspring2.mutation()

            knights_new.append(Knight(chromosome=offspring1))
            knights_new.append(Knight(chromosome=offspring2))

        self.knights = knights_new
        self.nb_generations += 1


    def check_population(self):

        for knight in self.knights:
            knight.check_moves()
    