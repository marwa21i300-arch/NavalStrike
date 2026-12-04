class Board:

    def __init__(self):
        self.size = 10
        self.grid = []

        for row in range(self.size):
            self.grid.append([None] * self.size)

        self.ships = []