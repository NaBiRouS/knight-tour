import numpy as np

class Knight:
    def __init__(self):
        self.position = (0, 0)  
        self.assignment = []  # Sequence of moves
        self.path = [self.position]  # positions visited
        self.moves = {
            1: (-2, 1),  2: (-1, 2),  3: (1, 2),  4: (2, 1),
            5: (2, -1), 6: (1, -2), 7: (-1, -2), 8: (-2, -1)
        }

    def move_forward(self, direction):
        dx, dy = self.moves[direction]
        x, y = self.position
        return x + dx, y + dy

    def move_backward(self, direction):
        dx, dy = self.moves[direction]
        x, y = self.position
        return x - dx, y - dy

    def consistent(self, direction):
        new_position = self.move_forward(direction)
        x, y = new_position
        # sheck bounds and not visited
        if 0 <= x < 8 and 0 <= y < 8 and new_position not in self.path:
            return True
        return False

    def add_move(self, direction):
        self.assignment.append(direction)
        self.position = self.move_forward(direction)
        self.path.append(self.position)

    def remove_move(self, direction):
        self.assignment.pop()
        self.path.pop()
        self.position = self.move_backward(direction)
