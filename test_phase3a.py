"""
Test Phase 3a: Minimax without node counting
"""

from game import create_board, print_board, get_next_open_row, drop_piece
from minimax import minimax

print("=" * 50)
print("Testing Minimax (Phase 3a)")
print("=" * 50)

# Test 1: Empty board at depth 1
print("\n[Test 1] Empty board, depth=1")
board = create_board()
score, best_col, nodes = minimax(board, 1, True)
print(f"Best move: column {best_col}")
print(f"Score: {score}")
print(f"Nodes: {nodes}")
assert best_col is not None, "FAIL: minimax should return a column"
assert 0 <= best_col <= 6, f"FAIL: column {best_col} is out of range (0-6)"
print("✓ PASS: returns valid column")

# Test 2: Empty board at depth 2
print("\n[Test 2] Empty board, depth=2")
board = create_board()
score, best_col, nodes = minimax(board, 2, True)
print(f"Best move: column {best_col}")
print(f"Score: {score}")
print(f"Nodes: {nodes}")
assert best_col is not None, "FAIL: minimax should return a column"
assert 0 <= best_col <= 6, f"FAIL: column {best_col} is out of range (0-6)"
print("✓ PASS: returns valid column")

# Test 3: Empty board at depth 3
print("\n[Test 3] Empty board, depth=3")
board = create_board()
score, best_col, nodes = minimax(board, 3, True)
print(f"Best move: column {best_col}")
print(f"Score: {score}")
print(f"Nodes: {nodes}")
assert best_col is not None, "FAIL: minimax should return a column"
assert 0 <= best_col <= 6, f"FAIL: column {best_col} is out of range (0-6)"
print("✓ PASS: returns valid column")

# Test 4: Board with a threat - AI should defend or attack
print("\n[Test 4] Board with opponent having 3 in a row horizontally")
board = create_board()
# Place player pieces at bottom: 3 in a row in columns 0, 1, 2
for col in range(3):
    row = 5
    drop_piece(board, row, col, 1)
print_board(board)
score, best_col, nodes = minimax(board, 2, True)
print(f"AI's best move: column {best_col}")
print(f"Score: {score}")
print(f"Nodes: {nodes}")
# AI should play in column 3 to block
assert best_col == 3, f"FAIL: AI should block at column 3, got {best_col}"
print("✓ PASS: AI correctly blocks threat")

# Test 5: Board with AI having 3 in a row - should win
print("\n[Test 5] Board with AI having 3 in a row horizontally at bottom")
board = create_board()
# Place AI pieces at bottom: 3 in a row in columns 0, 1, 2
for col in range(3):
    row = 5
    drop_piece(board, row, col, 2)
print_board(board)
score, best_col, nodes = minimax(board, 2, True)
print(f"AI's best move: column {best_col}")
print(f"Score: {score}")
print(f"Nodes: {nodes}")
# AI should play in column 3 to win
assert best_col == 3, f"FAIL: AI should win at column 3, got {best_col}"
assert score > 50000, f"FAIL: winning move should have high score, got {score}"
print("✓ PASS: AI correctly wins")

print("\n" + "=" * 50)
print("All tests passed! Phase 3a is complete. ✓")
print("=" * 50)
