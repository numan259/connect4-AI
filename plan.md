# Plan



markdown
# Connect Four AI — Project Plan
## Goal
Implement Connect Four with two AI agents:
1. Minimax (no pruning)
2. Minimax with Alpha-Beta pruning

Compare them by: nodes expanded, time taken, and move quality.

---

## Phase 1: Basic Game Engine ✓
Create `game.py`
- 6x7 board represented as a 2D list (0=empty, 1=player, 2=AI)
- `create_board()` — returns empty 6x7 board
- `drop_piece(board, row, col, piece)` — places a piece
- `is_valid_location(board, col)` — checks if column is not full
- `get_next_open_row(board, col)` — returns the next empty row in a column
- `winning_move(board, piece)` — checks horizontal, vertical, diagonal wins
- `is_terminal_node(board)` — returns True if game is over
- `get_valid_locations(board)` — returns list of valid columns
- `print_board(board)` — prints board to console

## Phase 2: Scoring / Heuristic ✓
### 2a
Add `evaluate_window(window, piece)` only. Test it manually by calling it with hardcoded windows and printing results before moving on.

### 2b
Add `score_position(board, piece)` using evaluate_window. Test by printing the score of an empty board (should be 0 or close).

## Phase 3: Minimax (No Pruning) ✓
### 3a
Add minimax but WITHOUT node counting first. Just get it returning the correct column. Test by calling it on an empty board at depth 1, 2, 3.

### 3b
Add node counting to the working minimax. Verify it returns a number greater than 0.

## Phase 4: Alpha-Beta ✓
### 4a
Copy minimax and add alpha-beta logic only. No node counting yet. Verify it picks the SAME column as minimax on the same board positions.

### 4b
Add node counting. Verify alpha-beta nodes < minimax nodes at same depth. This is your sanity check — if alpha-beta expands MORE nodes something is wrong.

## Phase 5: Experiment Runner ✓
Create `experiment.py`
- Run both algorithms on the same board positions
- Test at depth 1, 2, 3, 4, 5
- For each depth record:
  - nodes expanded (minimax vs alpha-beta)
  - time taken in milliseconds
- Print results as a table
- Save results to `results.csv`

## Phase 6: Main Game Loop ✓
Create `main.py`
- Text-based game in terminal
- Human plays as Player 1
- AI plays as Player 2 using alpha-beta (depth 4)
- After each AI move, print: nodes expanded + time taken
- Declare winner at end

## Phase 7: Visualization ✓
Create `visualize.py`
- Use matplotlib
- Plot: nodes expanded vs depth (both algorithms on same graph)
- Plot: time taken vs depth
- Save plots as `nodes_expanded.png` and `time_taken.png`

---

## File Structure
```
connect4-ai/
├── game.py
├── minimax.py
├── experiment.py
├── main.py
├── visualize.py
├── results.csv
├── nodes_expanded.png
├── time_taken.png
└── plan.md
```

## Notes for implementation
- Board row 0 is the TOP, row 5 is the BOTTOM
- Pieces fall to the lowest empty row in a column
- AI is always piece = 2, human is piece = 1
- Depth 4 is good for testing, depth 5-6 for final experiments
```
