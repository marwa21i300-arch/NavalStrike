
import random


class GameManager:

    def __init__(self, player_name, player_board, computer_board):
        self.player_name = player_name
        self.player_board = player_board
        self.computer_board = computer_board

        self.current_turn = "player"
        self.game_over = False
        self.winner = None

        self.player_attacked = set()
        self.computer_attacked = set()
        self.computer_targets = []

    def get_current_turn(self):
        return self.current_turn

    def switch_turn(self):
        self.current_turn = (
            "computer" if self.current_turn == "player" else "player"
        )

    def check_winner(self, board):
        return all(ship.is_sunk() for ship in board.ships)

    def attack(self, board, row, col, attacked_cells):

        if self.game_over:
            return {"valid": False, "message": "Game is over"}

        if not (0 <= row < 10 and 0 <= col < 10):
            return {"valid": False, "message": "Invalid position"}

        if (row, col) in attacked_cells:
            return {"valid": False, "message": "Cell already attacked"}

        attacked_cells.add((row, col))
        target = board.grid[row][col]

        if target is None:
            return {"valid": True, "result": "miss"}

        target.hits.add((row, col))

        if target.is_sunk():
            return {
                "valid": True,
                "result": "sunk",
                "ship": target.name,
                "message": f"{target.name} destroyed!"
            }

        return {
            "valid": True,
            "result": "hit",
            "ship": target.name,
            "message": "Hit!"
        }

    def choose_computer_target(self):

        self.computer_targets = [
            cell for cell in self.computer_targets
            if cell not in self.computer_attacked
        ]

        if self.computer_targets:
            return self.computer_targets.pop(0)

        available_cells = [
            (row, col)
            for row in range(10)
            for col in range(10)
            if (row, col) not in self.computer_attacked
        ]

        return random.choice(available_cells) if available_cells else None

    def add_neighbouring_targets(self, row, col):

        neighbours = [
            (row - 1, col),
            (row + 1, col),
            (row, col - 1),
            (row, col + 1)
        ]

        for r, c in neighbours:
            cell = (r, c)

            if (
                0 <= r < 10
                and 0 <= c < 10
                and cell not in self.computer_attacked
                and cell not in self.computer_targets
            ):
                self.computer_targets.append(cell)

    def player_attack(self, row, col):

        if self.current_turn != "player" or self.game_over:
            return {"valid": False, "message": "Not your turn"}

        result = self.attack(
            self.computer_board, row, col, self.player_attacked
        )

        if not result["valid"]:
            return result

        if self.check_winner(self.computer_board):
            self.game_over = True
            self.winner = self.player_name
            result["game_over"] = True
            result["winner"] = self.winner
            return result

        result["game_over"] = False
        self.switch_turn()
        return result

    def computer_attack(self, row, col):

        if self.current_turn != "computer" or self.game_over:
            return {"valid": False, "message": "Not computer's turn"}

        result = self.attack(
            self.player_board, row, col, self.computer_attacked
        )

        if not result["valid"]:
            return result

        if result["result"] == "hit":
            self.add_neighbouring_targets(row, col)

        elif result["result"] == "sunk":
            self.computer_targets.clear()

        if self.check_winner(self.player_board):
            self.game_over = True
            self.winner = "Computer"
            result["game_over"] = True
            result["winner"] = self.winner
            return result

        result["game_over"] = False
        self.switch_turn()
        return result
