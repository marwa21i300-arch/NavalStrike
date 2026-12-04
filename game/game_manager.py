class GameManager:

    def __init__(self, player1, player2):
        self.players = [player1, player2]
        self.current_turn = 0

    def get_current_player(self):
        return self.players[self.current_turn]

    def switch_turn(self):
        self.current_turn = 1 - self.current_turn