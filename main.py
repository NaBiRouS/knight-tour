from population import Population
from tools import animate


population = Population(population_size=50)

while True:
    population.check_population()

    best_solution, best_fitness = population.evaluate()
    
    print(f"Fitness =",best_fitness)
    
    if best_fitness == 64:
        break

    population.create_new_generation()
    



path = best_solution.path
animate(path)
