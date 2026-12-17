
class Ship:

    def __init__(self, name, size):
        self.name = name
        self.size = size
        self.positions = []
        self.hits = set()

    def is_sunk(self):
        return len(self.hits) >= self.size
