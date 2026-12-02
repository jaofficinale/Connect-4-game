import random
import math

def menu():
    print("Connect 4 Pop Up Game")
    rows = int(input("Choose the row(minimal 4)"))
    while rows<4 :
        print("Invalid row, please repeat!") 
        rows = int(input("Choose the row(minimal 4)"))
    else:
        p1_type = int(input("Player 1 (1-Comp ; 2-Human):"))
        
    if p1_type == 1:
        p1_level =int(input("Level of Computer 1 (1 or 2):"))
        p2_type = int(input("Player 2 (1-Comp ; 2-Human)"))
    else:
        p1_level = 0
        p2_type = int(input("Player 2 (1-Comp ; 2-Human)"))
    
    if p2_type==1:
        p2_level = int(input("Level of Computer 2 (1 or 2):"))
    else:
        p2_level = 0
    print("Let's start the game!")
    
    board = [0] * (7 * rows)
    turn = 1

    while True:
        display_board(board)
        print("Player", turn, "to move")

        if turn == 1:
            player_type = p1_type
            level = p1_level
        else:
            player_type = p2_type
            level = p2_level

        if player_type == 1:
            col, pop = computer_move(board, turn, level)
            print("Computer chose column", col, "pop:", pop)
        else:
            col = -1
            while col < 0 or col > 6:
                text = input("Choose column (0-6): ")
                if text.isdigit():
                    col = int(text)
                    if col > 6:
                        print("Column must be between 0 and 6.")
                else:
                    print("Please type a number.")

            pop_text = ""
            while pop_text != "y" and pop_text != "n":
                pop_text = input("Pop out a disc? (y/n): ")
            pop = (pop_text == "y")

            if check_move(board, turn, col, pop) == False:
                print("Illegal move, try again.")
                continue

        board = apply_move(board, turn, col, pop)

        winner = check_victory(board, turn)
        if winner != 0:
            display_board(board)
            print("Player", winner, "wins!")
            break

        next_turn = 3 - turn
        can_move = False
        for c in range(7):
            for p in (False, True):
                if check_move(board, next_turn, c, p):
                    can_move = True
        if can_move == False:
            display_board(board)
            print("Draw!")
            break

        turn = next_turn
    pass

def check_move(board, turn, col, pop):
    rows = len(board)//7
    
    if col < 0:
        return False
    if col > 6:
        return False

    if pop == True:
        bottom_index = col
        disc_at_bottom = board[bottom_index]

        if disc_at_bottom == turn:
            return True
        else:
            return False

    if pop == False:
        top_row = rows - 1
        top_index = 7 * top_row + col
        disc_at_top = board[top_index]

        if disc_at_top == 0:
            return True
        else:
            return False

def apply_move(board, turn, col, pop):
    board = board.copy()
    rows = len(board)//7
    if pop == True :
        for i in range(rows  - 1):
            board[7*i + col] = board[7*(i+1) + col]
        board[7*(rows - 1) + col] = 0
    else:
        for i in range(rows):
            if board[7*i + col] == 0:
                board[7*i + col] = turn
                break
    return board

def check_victory(board, who_played):
    rows = len(board) // 7
    directions = [(0, 1), (1, 0), (1, 1), (1, -1)]
    player1_wins = False
    player2_wins = False

    for player in (1, 2):
        found = False

        for i in range(rows):
            for j in range(7):
                if board[7 * i + j] != player:
                    continue

                for row_step, col_step in directions:
                    count = 1
                    for k in range(1, 4):
                        new_row = i + k * row_step
                        new_col = j + k * col_step

                        if new_row < 0 or new_row >= rows:
                            break
                        if new_col < 0 or new_col > 6:
                            break

                        if board[7 * new_row + new_col] == player:
                            count = count + 1
                        else:
                            break

                    if count == 4:
                        found = True

        if player == 1:
            player1_wins = found
        else:
            player2_wins = found

    if player1_wins and player2_wins:
        return 3 - who_played
    if player1_wins:
        return 1
    if player2_wins:
        return 2
    return 0

def computer_move(board, turn, level):
    other = 3 - turn

    legal_moves = []
    for col in range(7):
        for pop in (False, True):
            if check_move(board, turn, col, pop):
                legal_moves.append((col, pop))

    if level == 1:
        return random.choice(legal_moves)

    if level == 2:
        for move in legal_moves:
            col = move[0]
            pop = move[1]
            test_board = board[:]
            test_board = apply_move(test_board, turn, col, pop)
            if check_victory(test_board, turn) == turn:
                return (col, pop)

        safe_moves = []
        for move in legal_moves:
            col = move[0]
            pop = move[1]
            test_board = board[:]
            test_board = apply_move(test_board, turn, col, pop)

            opponent_can_win = False
            for c in range(7):
                for p in (False, True):
                    if check_move(test_board, other, c, p):
                        test_board2 = test_board[:]
                        test_board2 = apply_move(test_board2, other, c, p)
                        if check_victory(test_board2, other) == other:
                            opponent_can_win = True

            if opponent_can_win == False:
                safe_moves.append((col, pop))

        if len(safe_moves) > 0:
            return random.choice(safe_moves)

    return random.choice(legal_moves)

def display_board(board):
    rows = len(board) // 7
    symbols = {0: '.', 1: 'X', 2: 'O'}
    print()

    for i in range(rows - 1, -1, -1):
        line = ""
        for col in range(7):
            line = line + symbols[board[7 * i + col]] + " "
        print(line)

    print("0 1 2 3 4 5 6")
    print()
    pass

if __name__ == "__main__":
    menu()




    
