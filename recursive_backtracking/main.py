from Knight import Knight
from tools import animate
import numpy as np

def backtracking(knight, step=1):
    # cas de base if the knight has visited all 64 squares
    if step == 64:
        return True

    for direction in range(1, 9):  # Iterate in all 8 possible moves
        if knight.consistent(direction):
            knight.add_move(direction)
            if backtracking(knight, step + 1):  #  call Recursive
                return True
            knight.remove_move(direction)  # Backtrack

    return False

def main():
    # variables are the moves
    # definition domaine is 8
    # contraints    

    # implement ac3 next or forward checking for optimisation

    knight = Knight()
    backtracking(knight)

    print("Move sequence:", knight.assignment)
    print("Path:", knight.path)
    
    return knight

if __name__ == "__main__":
    knight = main()
    
    animate(list(np.array(knight.path)))
