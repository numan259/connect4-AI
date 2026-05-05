"""
Connect Four Game Engine
Basic board management, validation, and win detection
"""

def create_board():
    """Returns an empty 6x7 board (0=empty, 1=player, 2=AI)"""
    board = [[0 for _ in range(7)] for _ in range(6)]
    return board


def is_valid_location(board, col):
    """Checks if a column is not full"""
    return board[0][col] == 0


def get_next_open_row(board, col):
    """Returns the next empty row in a column (bottom-most empty row)"""
    for row in range(5, -1, -1):
        if board[row][col] == 0:
            return row
    return -1  # Column is full


def drop_piece(board, row, col, piece):
    """Places a piece on the board at the specified row and column"""
    board[row][col] = piece


def check_winning_move(board, piece):
    """Checks if the given piece has a winning move (4 in a row)"""
    # Check horizontal
    for row in range(6):
        for col in range(7 - 3):
            if all(board[row][col + i] == piece for i in range(4)):
                return True
    
    # Check vertical
    for row in range(6 - 3):
        for col in range(7):
            if all(board[row + i][col] == piece for i in range(4)):
                return True
    
    # Check diagonal (bottom-left to top-right)
    for row in range(6 - 3):
        for col in range(7 - 3):
            if all(board[row + i][col + i] == piece for i in range(4)):
                return True
    
    # Check diagonal (top-left to bottom-right)
    for row in range(3, 6):
        for col in range(7 - 3):
            if all(board[row - i][col + i] == piece for i in range(4)):
                return True
    
    return False


def is_terminal_node(board):
    """Returns True if game is over (either player won or board is full)"""
    # Check if either player has won
    if check_winning_move(board, 1) or check_winning_move(board, 2):
        return True
    
    # Check if board is full
    if all(board[0][col] != 0 for col in range(7)):
        return True
    
    return False


def get_valid_locations(board):
    """Returns a list of valid columns where a piece can be dropped"""
    valid_locations = []
    for col in range(7):
        if is_valid_location(board, col):
            valid_locations.append(col)
    return valid_locations


def print_board(board):
    """Prints the board to console"""
    print("\n")
    for row in board:
        print("| ", end="")
        for cell in row:
            if cell == 0:
                print(". ", end="")
            elif cell == 1:
                print("X ", end="")
            elif cell == 2:
                print("O ", end="")
        print("|")
    print("+" + "-" * 15 + "+")
    print("  0 1 2 3 4 5 6\n")


def evaluate_window(window, piece):
    """
    Scores a single window of 4 cells.
    Returns a score based on how many pieces of the given type are in the window.
    
    - 4 in a row: +100
    - 3 + empty: +5
    - 2 + empty: +2
    - opponent 3 + empty: -4
    """
    opponent_piece = 3 - piece  # If piece=1, opponent=2; if piece=2, opponent=1
    
    piece_count = window.count(piece)
    empty_count = window.count(0)
    opponent_count = window.count(opponent_piece)
    
    score = 0
    
    # 4 in a row = winning
    if piece_count == 4:
        score += 100
    # 3 pieces + 1 empty
    elif piece_count == 3 and empty_count == 1:
        score += 5
    # 2 pieces + 2 empty
    elif piece_count == 2 and empty_count == 2:
        score += 2
    # Opponent has 3 + 1 empty (block threat)
    elif opponent_count == 3 and empty_count == 1:
        score -= 4
    
    return score


def score_position(board, piece):
    """
    Evaluates the board strength for a given piece.
    Scans all possible windows of 4 and sums their scores.
    
    Includes:
    - Center column preference (+3 for each piece in center)
    - Horizontal windows
    - Vertical windows
    - Diagonal windows (both directions)
    """
    score = 0
    
    # Center column preference
    center_array = [board[row][3] for row in range(6)]
    center_count = center_array.count(piece)
    score += center_count * 3
    
    # Horizontal windows
    for row in range(6):
        for col in range(7 - 3):
            window = [board[row][col + i] for i in range(4)]
            score += evaluate_window(window, piece)
    
    # Vertical windows
    for col in range(7):
        for row in range(6 - 3):
            window = [board[row + i][col] for i in range(4)]
            score += evaluate_window(window, piece)
    
    # Diagonal windows (bottom-left to top-right)
    for row in range(6 - 3):
        for col in range(7 - 3):
            window = [board[row + i][col + i] for i in range(4)]
            score += evaluate_window(window, piece)
    
    # Diagonal windows (top-left to bottom-right)
    for row in range(3, 6):
        for col in range(7 - 3):
            window = [board[row - i][col + i] for i in range(4)]
            score += evaluate_window(window, piece)
    
    return score
