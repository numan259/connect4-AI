"""
Test Phase 2a: evaluate_window function
"""

from game import evaluate_window

print("=" * 50)
print("Testing evaluate_window() - Phase 2a")
print("=" * 50)

# Test 1: 4 in a row for piece 1
window = [1, 1, 1, 1]
score = evaluate_window(window, 1)
print(f"\n[1, 1, 1, 1] with piece=1: {score}")
print(f"Expected: 100 (4 in a row)")
assert score == 100, "FAIL: 4 in a row should be 100"
print("✓ PASS")

# Test 2: 3 in a row + empty for piece 1
window = [1, 1, 1, 0]
score = evaluate_window(window, 1)
print(f"\n[1, 1, 1, 0] with piece=1: {score}")
print(f"Expected: 5 (3 + empty)")
assert score == 5, "FAIL: 3 + empty should be 5"
print("✓ PASS")

# Test 3: 2 in a row + 2 empty for piece 1
window = [1, 1, 0, 0]
score = evaluate_window(window, 1)
print(f"\n[1, 1, 0, 0] with piece=1: {score}")
print(f"Expected: 2 (2 + 2 empty)")
assert score == 2, "FAIL: 2 + 2 empty should be 2"
print("✓ PASS")

# Test 4: Opponent has 3 + empty (defensive) for piece 1
window = [2, 2, 2, 0]
score = evaluate_window(window, 1)
print(f"\n[2, 2, 2, 0] with piece=1: {score}")
print(f"Expected: -4 (opponent 3 + empty)")
assert score == -4, "FAIL: opponent 3 + empty should be -4"
print("✓ PASS")

# Test 5: All empty (no threat, no opportunity)
window = [0, 0, 0, 0]
score = evaluate_window(window, 1)
print(f"\n[0, 0, 0, 0] with piece=1: {score}")
print(f"Expected: 0 (all empty)")
assert score == 0, "FAIL: all empty should be 0"
print("✓ PASS")

# Test 6: Mixed pieces (no scoring)
window = [1, 2, 1, 0]
score = evaluate_window(window, 1)
print(f"\n[1, 2, 1, 0] with piece=1: {score}")
print(f"Expected: 0 (mixed pieces)")
assert score == 0, "FAIL: mixed pieces should be 0"
print("✓ PASS")

# Test 7: Same test with piece=2
window = [2, 2, 2, 2]
score = evaluate_window(window, 2)
print(f"\n[2, 2, 2, 2] with piece=2: {score}")
print(f"Expected: 100 (4 in a row for piece 2)")
assert score == 100, "FAIL: 4 in a row should be 100 for piece 2"
print("✓ PASS")

print("\n" + "=" * 50)
print("All tests passed! Phase 2a is complete. ✓")
print("=" * 50)
