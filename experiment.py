"""
Phase 5: Experiment Runner
Compares minimax and alpha-beta pruning algorithms
Records nodes expanded and time taken at various depths
"""

import time
import csv
from game import create_board, drop_piece, get_next_open_row
from minimax import minimax, minimax_alpha_beta


def create_test_positions():
    """Create various board positions for testing"""
    positions = []
    
    # Position 1: Empty board
    board1 = create_board()
    positions.append(("Empty Board", board1))
    
    # Position 2: Few pieces at bottom
    board2 = create_board()
    positions_data = [(5, 0, 1), (5, 1, 2), (5, 2, 1), (5, 3, 2)]
    for row, col, piece in positions_data:
        drop_piece(board2, row, col, piece)
    positions.append(("Few Pieces", board2))
    
    # Position 3: More pieces
    board3 = create_board()
    positions_data = [
        (5, 0, 1), (5, 1, 2), (5, 2, 1), (5, 3, 2), (5, 4, 1), (5, 5, 2),
        (4, 1, 2), (4, 2, 1), (4, 3, 2)
    ]
    for row, col, piece in positions_data:
        drop_piece(board3, row, col, piece)
    positions.append(("Medium Position", board3))
    
    return positions


def run_experiments():
    """Run both algorithms on test positions at various depths"""
    
    print("=" * 80)
    print("CONNECT FOUR AI - EXPERIMENT RUNNER (Phase 5)")
    print("=" * 80)
    
    test_positions = create_test_positions()
    depths = [1, 2, 3, 4, 5]
    results = []
    
    for pos_name, board in test_positions:
        print(f"\n{'─' * 80}")
        print(f"Testing: {pos_name}")
        print(f"{'─' * 80}")
        
        for depth in depths:
            print(f"\nDepth {depth}:")
            
            # Test Minimax
            start = time.time()
            score_mm, col_mm, nodes_mm = minimax(board, depth, True)
            time_mm = (time.time() - start) * 1000  # Convert to milliseconds
            
            # Test Alpha-Beta
            start = time.time()
            score_ab, col_ab, nodes_ab = minimax_alpha_beta(board, depth, float('-inf'), float('inf'), True)
            time_ab = (time.time() - start) * 1000  # Convert to milliseconds
            
            # Calculate efficiency
            if nodes_mm > 0:
                efficiency = (1 - nodes_ab / nodes_mm) * 100
            else:
                efficiency = 0
            
            # Store results
            results.append({
                'position': pos_name,
                'depth': depth,
                'minimax_nodes': nodes_mm,
                'alpha_beta_nodes': nodes_ab,
                'minimax_time_ms': time_mm,
                'alpha_beta_time_ms': time_ab,
                'pruning_efficiency': efficiency
            })
            
            # Print results
            print(f"  Minimax:    {nodes_mm:6d} nodes  |  {time_mm:8.2f} ms")
            print(f"  Alpha-Beta: {nodes_ab:6d} nodes  |  {time_ab:8.2f} ms")
            print(f"  Efficiency: {efficiency:6.1f}% nodes pruned")
    
    return results


def print_summary_table(results):
    """Print a summary table of all results"""
    
    print("\n" + "=" * 80)
    print("SUMMARY TABLE - ALL POSITIONS")
    print("=" * 80)
    
    # Group by depth
    for depth in [1, 2, 3, 4, 5]:
        depth_results = [r for r in results if r['depth'] == depth]
        if not depth_results:
            continue
        
        print(f"\n{'─' * 80}")
        print(f"DEPTH {depth}")
        print(f"{'─' * 80}")
        print(f"{'Position':<20} {'Minimax':<20} {'Alpha-Beta':<20} {'Efficiency':<10}")
        print(f"{'':20} {'Nodes':<8} {'Time(ms)':<10} {'Nodes':<8} {'Time(ms)':<10} {'Pruned':<10}")
        print(f"{'-' * 80}")
        
        for result in depth_results:
            pos = result['position']
            mm_nodes = result['minimax_nodes']
            mm_time = result['minimax_time_ms']
            ab_nodes = result['alpha_beta_nodes']
            ab_time = result['alpha_beta_time_ms']
            eff = result['pruning_efficiency']
            
            print(f"{pos:<20} {mm_nodes:<8d} {mm_time:>8.2f}    {ab_nodes:<8d} {ab_time:>8.2f}    {eff:>6.1f}%")


def save_to_csv(results, filename='results.csv'):
    """Save results to CSV file"""
    
    keys = ['position', 'depth', 'minimax_nodes', 'alpha_beta_nodes', 
            'minimax_time_ms', 'alpha_beta_time_ms', 'pruning_efficiency']
    
    try:
        with open(filename, 'w', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=keys)
            writer.writeheader()
            writer.writerows(results)
        print(f"\n✓ Results saved to {filename}")
    except Exception as e:
        print(f"\n✗ Error saving to {filename}: {e}")


if __name__ == "__main__":
    # Run all experiments
    results = run_experiments()
    
    # Print summary table
    print_summary_table(results)
    
    # Save to CSV
    save_to_csv(results)
    
    print("\n" + "=" * 80)
    print("EXPERIMENT COMPLETE")
    print("=" * 80)
