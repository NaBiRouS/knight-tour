from chromosome import Chromosome, Genes
from enum import Enum
import random
import numpy as np



class Move(Enum):
    FORWARD  = 1
    BACKWARD = -1


class Cycling:
    def __init__(self):
        self.movement = random.choice(list(Move))
        self.directions = Genes().to_list()

    def next(self, direction):
        for index, arr in enumerate(self.directions): 
            if np.array_equal(arr, direction): break

        return self.directions[(index + self.movement.value) % 8]
        
    

class Knight:
    def __init__(self , chromosome=None):
        self.position = np.array([0,0]) # (y,x)
        self.chromosome = chromosome if chromosome is not None else Chromosome()
        self.path = [self.position] 
        self.fitness = 0
        self.visited_positions = [np.array([0,0])]
    


    # move the knight forward using a direction (a numpy array)
    def move_forward(self, direction):
        new_position = np.array([self.position[0] + direction[0], self.position[1] + direction[1]])
        return new_position


    # move the knight backward by reversing the move direction
    def move_backward(self, direction):
        new_position = np.array([self.position[0] - direction[0], self.position[1] - direction[1]])
        return new_position
    

    def validate_position(self, position):
        y, x = position 
        in_visited = False
        for visited in self.visited_positions: 
            if np.array_equal(position, visited): in_visited = True
        if (0 <= x < 8) and (0 <= y < 8) and not in_visited:
            self.visited_positions.append(position)
            return True
        return False

    def evaluate_fitness(self):
        # reset fitness and visited positions before evaluation
        self.fitness = len(self.path) 
        return self.fitness

    
    def check_moves(self):
        
        cycling = Cycling()
        self.visited_positions = [np.array([0,0])]
        step = 0

        while step<63: # 63 step 

            direction0 = self.chromosome.genes[step]

            self.position = self.move_forward(direction0)

            status = self.validate_position(self.position)
            
            direction = direction0

            while status == False:

                self.position = self.move_backward(direction)

                direction = cycling.next(direction)

                if np.array_equal(direction, direction0) : break

                self.position = self.move_forward(direction)

                status = self.validate_position(self.position)


            if status == False : break

            self.chromosome.genes[step] = direction
            step += 1

            self.path.append(self.position)
        
        
        self.evaluate_fitness()  # for tournament_selection and population.evaluate()


                
            



                

            

