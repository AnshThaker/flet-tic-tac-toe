class Game:
    def __init__(self):
        self.current_player = "X"
        self.board = [
            "", "", "",
            "", "", "",
            "", "", ""
        ]
        self.winning_combinations = [
            [0, 1, 2],  # Top row
            [3, 4, 5],  # Middle row
            [6, 7, 8],  # Bottom row
            [0, 3, 6],  # Left column
            [1, 4, 7],  # Middle column
            [2, 5, 8],  # Right column
            [0, 4, 8],  # Diagonal from top-left to bottom-right
            [2, 4, 6]   # Diagonal from top-right to bottom-left
        ]

    def next_turn(self):
        if self.current_player == "X":
            self.current_player = "O"
        else:
            self.current_player = "X"

    def check_winner(self):
        for combination in self.winning_combinations:
            a, b, c = combination
            if self.board[a] == self.board[b] == self.board[c] != "":
                return self.board[a]
        return None

    def check_draw(self):
        return all(self.board)

    def reset_game(self):
        self.current_player = "X"
        self.board = [
            "", "", "",
            "", "", "",
            "", "", ""
        ]
