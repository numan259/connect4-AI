"""
Test Phase 2b: score_position function
"""

from game import create_board, drop_piece, score_position, get_next_open_row

print("=" * 50)
print("Testing score_position() - Phase 2b")
print("=" * 50)

# Test 1: Empty board
board = create_board()
score = score_position(board, 1)
print(f"\nEmpty board score for piece 1: {score}")
print(f"Expected: 0 (no pieces placed yet)")
assert score == 0, f"FAIL: Empty board should score 0, got {score}"
print("✓ PASS")

# Test 2: Single piece in center
board = create_board()
row = get_next_open_row(board, 3)  # Center column
drop_piece(board, row, 3, 1)
score = score_position(board, 1)
print(f"\nOne piece in center column (piece 1): {score}")
print(f"Expected: 3 (center bonus)")
assert score == 3, f"FAIL: One center piece should score 3, got {score}"
print("✓ PASS")

# Test 3: Three pieces in center (high score)
board = create_board()
for i in range(3):
    row = get_next_open_row(board, 3)
    drop_piece(board, row, 3, 1)
score = score_position(board, 1)
print(f"\nThree pieces in center column (piece 1): {score}")
print(f"Expected: >9 (center bonus + threat evaluation)")
assert score > 9, f"FAIL: Three center pieces should score > 9, got {score}"
print("✓ PASS")

# Test 4: Board with some horizontal threat
board = create_board()
# Place 3 pieces of type 1 horizontally at the bottom
for col in range(3):
    row = 5  # Bottom row
    drop_piece(board, row, col, 1)
score_p1 = score_position(board, 1)
score_p2 = score_position(board, 2)
print(f"\nThree pieces horizontally (piece 1): {score_p1}")
print(f"Score for piece 2 (opponent): {score_p2}")
print(f"Expected p1 > 0 (threat potential), p2 < 0 (must block)")
assert score_p1 > 0, "FAIL: Score should be positive for piece with threat"
assert score_p2 < 0, "FAIL: Score should be negative when opponent threatens"
print("✓ PASS")

# Test 5: Symmetry - piece 1 and piece 2 should score same on symmetric board
board = create_board()
for col in range(3):
    row = 5
    drop_piece(board, row, col, 1)
for col in range(4, 7):
    row = 5
    drop_piece(board, row, col, 2)
score_p1 = score_position(board, 1)
score_p2 = score_position(board, 2)
print(f"\nSymmetric board: piece 1 score = {score_p1}, piece 2 score = {score_p2}")
print(f"Expected: scores should be equal for symmetric positions")
assert score_p1 == score_p2, f"FAIL: Symmetric positions should score equally, got {score_p1} vs {score_p2}"
print("✓ PASS")

print("\n" + "=" * 50)
print("All tests passed! Phase 2b is complete. ✓")
print("=" * 50)
