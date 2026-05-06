import numpy as np
import random

# define the knight's possible moves
class Genes():
    def __init__(self):         #( y, x)     #          x             
        self.up_right = np.array([-2, 1])    #    _____________>    
        self.up_left = np.array([-2, -1])    #    |0,0              
        self.down_right = np.array([2, 1])   #    |                
        self.down_left = np.array([2, -1])   #    |               
        self.left_up = np.array([-1, -2])    #  y |               
        self.left_down = np.array([1, -2])   #    |                
        self.right_up = np.array([-1, 2])    #    |                 
        self.right_down = np.array([1, 2])   #    *             
        
    
    def to_list(self):
                                                        # forward  ------>
                                                        # backward <------
        return [self.up_right, self.right_up, self.right_down, self.down_right, self.down_left,  self.left_down, self.left_up, self.up_left]
    



class Chromosome():
    def __init__(self, genes=None):
        if genes is None:
            possible_moves = Genes().to_list()
            self.genes = [random.choice(possible_moves) for _ in range(63)]
        else:
            self.genes = genes


    def crossover(self, partner):
        crossover_point = random.randint(1, len(self.genes)-1) # ensure both parents contribute genes to the offspring

        offspring1_genes = self.genes[:crossover_point] + partner.genes[crossover_point:]
        offspring2_genes = partner.genes[:crossover_point] + self.genes[crossover_point:]
        
        offspring1 = Chromosome(genes=offspring1_genes)
        offspring2 = Chromosome(genes=offspring2_genes)
        return offspring1, offspring2

    def mutation(self, mutation_probability=0.001):
        possible_moves = Genes().to_list()
        
        for i in range(len(self.genes)):
            if random.random() <= mutation_probability:
                self.genes[i] = random.choice(possible_moves)