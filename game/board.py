
import random


class Board:

    def __init__(self):
        self.size = 10
        self.grid = [
            [None for _ in range(self.size)]
            for _ in range(self.size)
        ]
        self.ships = []

    def can_place_ship(self, row, col, ship_size, direction):

        positions = []

        for i in range(ship_size):

            if direction == "Horizontal":
                r = row
                c = col + i
            else:
                r = row + i
                c = col

            if r >= self.size or c >= self.size:
                return None

            if self.grid[r][c] is not None:
                return None

            positions.append((r, c))

        return positions

    def place_ship(self, ship, row, col, direction):

        positions = self.can_place_ship(
            row, col, ship.size, direction
        )

        if positions is None:
            return False

        for r, c in positions:
            self.grid[r][c] = ship
            ship.positions.append((r, c))

        self.ships.append(ship)
        return True

    def place_computer_ships(self):

        ship_details = [
            ("Carrier", 5),
            ("Battleship", 4),
            ("Cruiser", 3),
            ("Submarine", 3),
            ("Destroyer", 2)
        ]

        for name, size in ship_details:

            ship = Ship(name, size)

            placed = False

            while not placed:

                row = random.randint(0, 9)
                col = random.randint(0, 9)

                direction = random.choice([
                    "Horizontal",
                    "Vertical"
                ])

                placed = self.place_ship(
                    ship, row, col, direction
                )

    def __init_ship_placeholder(self):
        pass


from game.ship import Ship
