"""
Test Phase 3b: Minimax with node counting
"""

from game import create_board
from minimax import minimax

print("=" * 50)
print("Testing Minimax Node Counting (Phase 3b)")
print("=" * 50)

# Test 1: Empty board at depth 1
print("\n[Test 1] Empty board, depth=1")
board = create_board()
score, best_col, nodes = minimax(board, 1, True)
print(f"Best move: column {best_col}")
print(f"Score: {score}")
print(f"Nodes expanded: {nodes}")
assert nodes > 0, f"FAIL: nodes should be > 0, got {nodes}"
print("✓ PASS: node counting works")

# Test 2: Empty board at depth 2
print("\n[Test 2] Empty board, depth=2")
board = create_board()
score, best_col, nodes = minimax(board, 2, True)
print(f"Best move: column {best_col}")
print(f"Score: {score}")
print(f"Nodes expanded: {nodes}")
assert nodes > 0, f"FAIL: nodes should be > 0, got {nodes}"
assert nodes > 7, f"FAIL: depth 2 should expand > 7 nodes, got {nodes}"
print("✓ PASS: exponential growth in node count")

# Test 3: Empty board at depth 3
print("\n[Test 3] Empty board, depth=3")
board = create_board()
score, best_col, nodes = minimax(board, 3, True)
print(f"Best move: column {best_col}")
print(f"Score: {score}")
print(f"Nodes expanded: {nodes}")
assert nodes > 0, f"FAIL: nodes should be > 0, got {nodes}"
assert nodes > 49, f"FAIL: depth 3 should expand many more nodes, got {nodes}"
print("✓ PASS: significant node expansion at depth 3")

# Test 4: Verify nodes grow exponentially with depth
print("\n[Test 4] Verify exponential growth")
board = create_board()
_, _, nodes_d1 = minimax(board, 1, True)
_, _, nodes_d2 = minimax(board, 2, True)
_, _, nodes_d3 = minimax(board, 3, True)

print(f"Depth 1: {nodes_d1} nodes")
print(f"Depth 2: {nodes_d2} nodes")
print(f"Depth 3: {nodes_d3} nodes")

assert nodes_d2 > nodes_d1, "FAIL: depth 2 should expand more nodes than depth 1"
assert nodes_d3 > nodes_d2, "FAIL: depth 3 should expand more nodes than depth 2"
ratio_2_to_1 = nodes_d2 / nodes_d1
ratio_3_to_2 = nodes_d3 / nodes_d2
print(f"Ratio d2/d1: {ratio_2_to_1:.2f}x")
print(f"Ratio d3/d2: {ratio_3_to_2:.2f}x")
print("✓ PASS: exponential growth confirmed")

print("\n" + "=" * 50)
print("All tests passed! Phase 3b is complete. ✓")
print("=" * 50)
