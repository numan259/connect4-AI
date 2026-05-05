"""
Test Phase 4a: Alpha-Beta Pruning without node counting
"""

from game import create_board, print_board, get_next_open_row, drop_piece
from minimax import minimax, minimax_alpha_beta

print("=" * 50)
print("Testing Alpha-Beta Pruning (Phase 4a)")
print("=" * 50)

# Test 1: Empty board at depth 1
print("\n[Test 1] Empty board, depth=1")
board = create_board()
score_mm, best_col_mm, _ = minimax(board, 1, True)
score_ab, best_col_ab = minimax_alpha_beta(board, 1, float('-inf'), float('inf'), True)
print(f"Minimax:      column {best_col_mm}, score {score_mm}")
print(f"Alpha-Beta:   column {best_col_ab}, score {score_ab}")
assert best_col_mm == best_col_ab, f"FAIL: Different moves! MM={best_col_mm}, AB={best_col_ab}"
assert score_mm == score_ab, f"FAIL: Different scores! MM={score_mm}, AB={score_ab}"
print("✓ PASS: Same move and score")

# Test 2: Empty board at depth 2
print("\n[Test 2] Empty board, depth=2")
board = create_board()
score_mm, best_col_mm, _ = minimax(board, 2, True)
score_ab, best_col_ab = minimax_alpha_beta(board, 2, float('-inf'), float('inf'), True)
print(f"Minimax:      column {best_col_mm}, score {score_mm}")
print(f"Alpha-Beta:   column {best_col_ab}, score {score_ab}")
assert best_col_mm == best_col_ab, f"FAIL: Different moves! MM={best_col_mm}, AB={best_col_ab}"
assert score_mm == score_ab, f"FAIL: Different scores! MM={score_mm}, AB={score_ab}"
print("✓ PASS: Same move and score")

# Test 3: Empty board at depth 3
print("\n[Test 3] Empty board, depth=3")
board = create_board()
score_mm, best_col_mm, _ = minimax(board, 3, True)
score_ab, best_col_ab = minimax_alpha_beta(board, 3, float('-inf'), float('inf'), True)
print(f"Minimax:      column {best_col_mm}, score {score_mm}")
print(f"Alpha-Beta:   column {best_col_ab}, score {score_ab}")
assert best_col_mm == best_col_ab, f"FAIL: Different moves! MM={best_col_mm}, AB={best_col_ab}"
assert score_mm == score_ab, f"FAIL: Different scores! MM={score_mm}, AB={score_ab}"
print("✓ PASS: Same move and score")

# Test 4: Board with opponent threat
print("\n[Test 4] Board with opponent having 3 in a row")
board = create_board()
for col in range(3):
    row = 5
    drop_piece(board, row, col, 1)
print_board(board)
score_mm, best_col_mm, _ = minimax(board, 2, True)
score_ab, best_col_ab = minimax_alpha_beta(board, 2, float('-inf'), float('inf'), True)
print(f"Minimax:      column {best_col_mm}, score {score_mm}")
print(f"Alpha-Beta:   column {best_col_ab}, score {score_ab}")
assert best_col_mm == best_col_ab, f"FAIL: Different moves! MM={best_col_mm}, AB={best_col_ab}"
assert score_mm == score_ab, f"FAIL: Different scores! MM={score_mm}, AB={score_ab}"
print("✓ PASS: Same move and score (correct blocking)")

# Test 5: Board with AI having 3 in a row
print("\n[Test 5] Board with AI having 3 in a row")
board = create_board()
for col in range(3):
    row = 5
    drop_piece(board, row, col, 2)
print_board(board)
score_mm, best_col_mm, _ = minimax(board, 2, True)
score_ab, best_col_ab = minimax_alpha_beta(board, 2, float('-inf'), float('inf'), True)
print(f"Minimax:      column {best_col_mm}, score {score_mm}")
print(f"Alpha-Beta:   column {best_col_ab}, score {score_ab}")
assert best_col_mm == best_col_ab, f"FAIL: Different moves! MM={best_col_mm}, AB={best_col_ab}"
assert score_mm == score_ab, f"FAIL: Different scores! MM={score_mm}, AB={score_ab}"
print("✓ PASS: Same move and score (correct winning move)")

# Test 6: Complex board position
print("\n[Test 6] Complex board position")
board = create_board()
# Add some random pieces
positions = [(5, 0, 1), (5, 1, 2), (5, 2, 1), (4, 1, 2), (4, 2, 1)]
for row, col, piece in positions:
    drop_piece(board, row, col, piece)
print_board(board)
score_mm, best_col_mm, _ = minimax(board, 2, True)
score_ab, best_col_ab = minimax_alpha_beta(board, 2, float('-inf'), float('inf'), True)
print(f"Minimax:      column {best_col_mm}, score {score_mm}")
print(f"Alpha-Beta:   column {best_col_ab}, score {score_ab}")
assert best_col_mm == best_col_ab, f"FAIL: Different moves! MM={best_col_mm}, AB={best_col_ab}"
assert score_mm == score_ab, f"FAIL: Different scores! MM={score_mm}, AB={score_ab}"
print("✓ PASS: Same move and score")

print("\n" + "=" * 50)
print("All tests passed! Phase 4a is complete. ✓")
print("=" * 50)
print("\nAlpha-Beta and Minimax make identical moves.")
print("Next: Phase 4b will verify that alpha-beta prunes nodes efficiently.")
