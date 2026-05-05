"""
Phase 6: Main Game Loop
Interactive Connect Four game with AI opponent
Human vs AI (using Alpha-Beta pruning at depth 4)
"""

import time
from game import (
    create_board,
    print_board,
    is_valid_location,
    get_next_open_row,
    drop_piece,
    get_valid_locations,
    check_winning_move,
    is_terminal_node,
)
from minimax import minimax_alpha_beta


def display_welcome():
    """Display welcome message and instructions"""
    print("\n" + "=" * 70)
    print(" " * 15 + "CONNECT FOUR - AI GAME")
    print("=" * 70)
    print("\nInstructions:")
    print("- You are X (Player 1), AI is O (Player 2)")
    print("- Enter a column number (0-6) to drop your piece")
    print("- The piece will fall to the lowest empty row")
    print("- First player to get 4 in a row wins!")
    print("- AI uses Alpha-Beta pruning algorithm at depth 4")
    print("-" * 70 + "\n")


def get_human_move(board):
    """Get valid column input from human player"""
    valid_locations = get_valid_locations(board)
    
    while True:
        try:
            user_input = input("Your move (choose column 0-6): ").strip()
            col = int(user_input)
            
            if col < 0 or col > 6:
                print(f"Error: Column must be between 0 and 6. Try again.")
                continue
            
            if col not in valid_locations:
                print(f"Error: Column {col} is full. Try another column.")
                continue
            
            return col
        
        except ValueError:
            print("Error: Please enter a valid number (0-6).")


def play_game():
    """Main game loop"""
    board = create_board()
    move_count = 0
    
    display_welcome()
    print_board(board)
    
    while True:
        # Human player's turn
        print("\n" + "─" * 70)
        print(f"MOVE {move_count + 1} - YOUR TURN (X)")
        print("─" * 70)
        
        col = get_human_move(board)
        row = get_next_open_row(board, col)
        drop_piece(board, row, col, 1)
        move_count += 1
        
        print(f"\nYou played column {col}.")
        print_board(board)
        
        # Check if human won
        if check_winning_move(board, 1):
            print("\n" + "=" * 70)
            print(" " * 20 + "🎉 YOU WIN! 🎉")
            print("=" * 70)
            break
        
        # Check if board is full (draw)
        if is_terminal_node(board):
            print("\n" + "=" * 70)
            print(" " * 25 + "DRAW!")
            print("=" * 70)
            break
        
        # AI player's turn
        print("\n" + "─" * 70)
        print(f"MOVE {move_count + 1} - AI TURN (O)")
        print("─" * 70)
        print("AI is thinking...")
        
        # Run AI with timing and node tracking
        start_time = time.time()
        score, ai_col, nodes_expanded = minimax_alpha_beta(
            board, depth=4, alpha=float('-inf'), beta=float('inf'), maximizing_player=True
        )
        elapsed_time = (time.time() - start_time) * 1000  # Convert to ms
        
        row = get_next_open_row(board, ai_col)
        drop_piece(board, row, ai_col, 2)
        move_count += 1
        
        print(f"\nAI played column {ai_col}.")
        print(f"Statistics: {nodes_expanded} nodes expanded | {elapsed_time:.2f} ms")
        print_board(board)
        
        # Check if AI won
        if check_winning_move(board, 2):
            print("\n" + "=" * 70)
            print(" " * 15 + "AI WINS! Better luck next time!")
            print("=" * 70)
            break
        
        # Check if board is full (draw)
        if is_terminal_node(board):
            print("\n" + "=" * 70)
            print(" " * 25 + "DRAW!")
            print("=" * 70)
            break


def main():
    """Entry point"""
    while True:
        try:
            play_game()
        except KeyboardInterrupt:
            print("\n\nGame interrupted by user.")
            break
        except Exception as e:
            print(f"\nAn error occurred: {e}")
            import traceback
            traceback.print_exc()
            break
        
        # Ask if user wants to play again
        print("\n" + "-" * 70)
        play_again = input("Play again? (yes/no): ").strip().lower()
        if play_again not in ['yes', 'y']:
            print("Thanks for playing! Goodbye.")
            break
        print("\n")


if __name__ == "__main__":
    main()
