
class tic_toe:
    def __init__(self):
        self.board = [[' ' for _ in range(3)] for _ in range(3)]
        self.current_player = 'X'

    def print_board(self):
        for row in self.board:
            print('|'.join(row))
            print('-' * 5)

    def make_move(self, row, col):
        if self.board[row][col] == ' ':
            self.board[row][col] = self.current_player
            if self.check_winner():
                print(f'Player {self.current_player} wins!')
                self.print_board()
                return True
            self.current_player = 'O' if self.current_player == 'X' else 'X'
            return False
        else:
            print('Invalid move. Try again.')
            return False

    def check_winner(self):
        # Check rows and columns
        for i in range(3):
            if all(self.board[i][j] == self.current_player for j in range(3)) or \
               all(self.board[j][i] == self.current_player for j in range(3)):
                return True
    
if __name__ == "__main__":
    game = tic_toe()
    game.print_board()
    while True:
        row = int(input(f'Player {game.current_player}, enter your move row (0-2): '))
        col = int(input(f'Player {game.current_player}, enter your move column (0-2): '))
        if game.make_move(row, col):
            break
        game.print_board()