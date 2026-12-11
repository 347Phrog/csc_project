def initialize_board():
    board = [
    ["bR", "bN", "bB", "bQ", "bK", "bB", "bN", "bR"], # Row 0 (Rank 8)
    ["bP", "bP", "bP", "bP", "bP", "bP", "bP", "bP"], # Row 1 (Rank 7)
    ["--", "--", "--", "--", "--", "--", "--", "--"], # Row 2 (Rank 6)
    ["--", "--", "--", "--", "--", "--", "--", "--"], # Row 3 (Rank 5)
    ["--", "--", "--", "--", "--", "--", "--", "--"], # Row 4 (Rank 4)
    ["--", "--", "--", "--", "--", "--", "--", "--"], # Row 5 (Rank 3)
    ["wP", "wP", "wP", "wP", "wP", "wP", "wP", "wP"], # Row 6 (Rank 2)
    ["wR", "wN", "wB", "wQ", "wK", "wB", "wN", "wR"]  # Row 7 (Rank 1)
]

    return board

def display_board(board):
    for row in board:
        print(" ".join(row))
'''def get_player_move():
    print("To move a piece you must specifiy the color, (b or w) ")
    move = input("What would you like to move ")

    return start,end,player

def is_valid_move(board, start, end, player):


'''

def main():
    b = initialize_board()
    display_board(b)


initialize_board()