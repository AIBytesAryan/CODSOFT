# CODSOFT AI INTERNSHIP - TASK 2
# TIC-TAC-TOE AI (Unbeatable Version)

import math  

def print_board(board):
    print()
    print(f"{board[0]} | {board[1]} | {board[2]}")
    print("--+---+--")
    print(f"{board[3]} | {board[4]} | {board[5]}")
    print("--+---+--")
    print(f"{board[6]} | {board[7]} | {board[8]}")
    print()

def check_winner(board):
    win_combos = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],  
        [0, 3, 6], [1, 4, 7], [2, 5, 8],  
        [0, 4, 8], [2, 4, 6]              
    ]
    for combo in win_combos:
        if board[combo[0]] == board[combo[1]] == board[combo[2]] != " ":
            return board[combo[0]]  
    if " " not in board:
        return "Tie"
    return None

def minimax(board, depth, is_maximizing):
    winner = check_winner(board)
    if winner == "O":
        return 1     
    elif winner == "X":
        return -1    
    elif winner == "Tie":
        return 0     

    if is_maximizing:  
        best_score = -math.inf
        for i in range(9):
            if board[i] == " ":
                board[i] = "O"
                score = minimax(board, depth + 1, False)
                board[i] = " "
                best_score = max(score, best_score)
        return best_score

    else:  
        best_score = math.inf
        for i in range(9):
            if board[i] == " ":
                board[i] = "X"
                score = minimax(board, depth + 1, True)
                board[i] = " "
                best_score = min(score, best_score)
        return best_score

def ai_move(board):
    best_score = -math.inf
    move = 0
    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            score = minimax(board, 0, False)
            board[i] = " "
            if score > best_score:
                best_score = score
                move = i
    board[move] = "O"

def play_game():
    board = [" "] * 9
    print("🎮 Welcome to Tic-Tac-Toe!")
    print_board(board)

    while True:
        try:
            move = int(input("Choose your move (1-9): ")) - 1
            if board[move] != " " or move not in range(9):
                print("Invalid move. Try again.")
                continue
        except ValueError:
            print("Please enter a number between 1-9.")
            continue

        board[move] = "X"
        print_board(board)

        if check_winner(board) is not None:
            break

        # AI move
        ai_move(board)
        print("AI made its move:")
        print_board(board)

        if check_winner(board) is not None:
            break

    winner = check_winner(board)
    if winner == "Tie":
        print("It's a tie! 😐")
    elif winner == "X":
        print("You win! 🏆")
    else:
        print("AI wins! 🤖 Better luck next time!")

play_game()
