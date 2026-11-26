


print("TIC TAC TOE GAME")

board = [" ", " ", " ",
         " ", " ", " ",
         " ", " ", " "]

def display_board():
    print()
    print(board[0] + " | " + board[1] + " | " + board[2])
    print("--+---+--")
    print(board[3] + " | " + board[4] + " | " + board[5])
    print("--+---+--")
    print(board[6] + " | " + board[7] + " | " + board[8])

display_board()

current_player = "X"

def make_move():
    global current_player

    position = int(input(f"Player {current_player}, enter position (1-9): "))

    if board[position - 1] == " ":
        board[position - 1] = current_player

        if current_player == "X":
            current_player = "O"
        else:
            current_player = "X"

    else:
        print("Position already occupied!")

def check_winner():
    winning_combinations = [
        [0, 1, 2],
        [3, 4, 5],
        [6, 7, 8],
        [0, 3, 6],
        [1, 4, 7],
        [2, 5, 8],
        [0, 4, 8],
        [2, 4, 6]
    ]

    for combination in winning_combinations:
        a, b, c = combination

        if board[a] == board[b] == board[c] != " ":
            return board[a]

    return None

def check_draw():
    return " " not in board

while True:
    display_board()
    make_move()

    winner = check_winner()

    if winner:
        display_board()
        print("Congratulations! Player", winner, "wins!")
        break

    if check_draw():
        display_board()
        print("Game Draw!")
        break
play_again = input("Do you want to play again? (yes/no): ")

if play_again.lower() == "yes":
    board = [" ", " ", " ",
             " ", " ", " ",
             " ", " ", " "]
    current_player = "X"
else:
    print("Thank you for playing!")