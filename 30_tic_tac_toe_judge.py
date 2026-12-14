# Problem 30: Tic Tac Toe Judge
# A 3x3 board is given as a list of lists with X, O or empty. Print who won, or Draw, or Game not finished.
# Input [['X','X','X'],['O','O',''],['','','']]
# Output X wins

board = [['X','X','X'],['O','O',''],['','','']]

# Check rows
winner = None
for row in board:
    if row[0] == row[1] == row[2] and row[0] != '':
        winner = row[0]
        break

# Check columns
if not winner:
    for col in range(3):
        if board[0][col] == board[1][col] == board[2][col] and board[0][col] != '':
            winner = board[0][col]
            break

# Check diagonals
if not winner:
    if board[0][0] == board[1][1] == board[2][2] and board[0][0] != '':
        winner = board[0][0]
    elif board[0][2] == board[1][1] == board[2][0] and board[0][2] != '':
        winner = board[0][2]

# Check if game is finished
if not winner:
    for row in board:
        for cell in row:
            if cell == '':
                print("Game not finished")
                exit()
    print("Draw")
else:
    print(f"{winner} wins")