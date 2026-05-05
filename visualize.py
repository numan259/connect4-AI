"""
Phase 7: Visualization
Creates comparison plots for minimax vs alpha-beta pruning
Generates graphs showing node expansion and time taken at different depths
"""

import csv
import matplotlib.pyplot as plt
import numpy as np


def read_results_csv(filename='results.csv'):
    """Read experimental results from CSV file"""
    results = []
    try:
        with open(filename, 'r') as f:
            reader = csv.DictReader(f)
            for row in reader:
                results.append({
                    'position': row['position'],
                    'depth': int(row['depth']),
                    'minimax_nodes': int(row['minimax_nodes']),
                    'alpha_beta_nodes': int(row['alpha_beta_nodes']),
                    'minimax_time': float(row['minimax_time_ms']),
                    'alpha_beta_time': float(row['alpha_beta_time_ms']),
                })
        print(f"✓ Loaded {len(results)} results from {filename}")
        return results
    except FileNotFoundError:
        print(f"✗ Error: {filename} not found. Run experiment.py first.")
        return None


def aggregate_by_depth(results):
    """Aggregate results by depth, averaging across positions"""
    depth_data = {}
    
    for result in results:
        depth = result['depth']
        if depth not in depth_data:
            depth_data[depth] = {
                'minimax_nodes': [],
                'alpha_beta_nodes': [],
                'minimax_time': [],
                'alpha_beta_time': [],
            }
        
        depth_data[depth]['minimax_nodes'].append(result['minimax_nodes'])
        depth_data[depth]['alpha_beta_nodes'].append(result['alpha_beta_nodes'])
        depth_data[depth]['minimax_time'].append(result['minimax_time'])
        depth_data[depth]['alpha_beta_time'].append(result['alpha_beta_time'])
    
    # Average each metric
    aggregated = {}
    for depth in sorted(depth_data.keys()):
        aggregated[depth] = {
            'minimax_nodes': np.mean(depth_data[depth]['minimax_nodes']),
            'alpha_beta_nodes': np.mean(depth_data[depth]['alpha_beta_nodes']),
            'minimax_time': np.mean(depth_data[depth]['minimax_time']),
            'alpha_beta_time': np.mean(depth_data[depth]['alpha_beta_time']),
        }
    
    return aggregated


def plot_nodes_expanded(aggregated):
    """Create plot: nodes expanded vs depth"""
    
    depths = sorted(aggregated.keys())
    minimax_nodes = [aggregated[d]['minimax_nodes'] for d in depths]
    alpha_beta_nodes = [aggregated[d]['alpha_beta_nodes'] for d in depths]
    
    fig, ax = plt.subplots(figsize=(10, 6))
    
    # Plot lines
    ax.plot(depths, minimax_nodes, 'o-', linewidth=2.5, markersize=8, 
            label='Minimax (no pruning)', color='#FF6B6B', alpha=0.8)
    ax.plot(depths, alpha_beta_nodes, 's-', linewidth=2.5, markersize=8, 
            label='Alpha-Beta Pruning', color='#4ECDC4', alpha=0.8)
    
    # Fill area between for visual impact
    ax.fill_between(depths, minimax_nodes, alpha_beta_nodes, alpha=0.1, color='gray')
    
    # Labels and formatting
    ax.set_xlabel('Search Depth', fontsize=12, fontweight='bold')
    ax.set_ylabel('Nodes Expanded', fontsize=12, fontweight='bold')
    ax.set_title('Connect Four AI: Nodes Expanded vs Search Depth', 
                 fontsize=14, fontweight='bold', pad=20)
    ax.set_xticks(depths)
    ax.set_yscale('log')
    ax.grid(True, alpha=0.3, linestyle='--')
    ax.legend(fontsize=11, loc='upper left', framealpha=0.9)
    
    # Add value labels on points
    for i, depth in enumerate(depths):
        ax.text(depth, minimax_nodes[i], f'{int(minimax_nodes[i])}', 
               ha='right', va='bottom', fontsize=9, fontweight='bold')
        ax.text(depth, alpha_beta_nodes[i], f'{int(alpha_beta_nodes[i])}', 
               ha='left', va='bottom', fontsize=9, fontweight='bold')
    
    plt.tight_layout()
    plt.savefig('nodes_expanded.png', dpi=300, bbox_inches='tight')
    print("✓ Saved plot: nodes_expanded.png")
    plt.close()


def plot_time_taken(aggregated):
    """Create plot: time taken vs depth"""
    
    depths = sorted(aggregated.keys())
    minimax_time = [aggregated[d]['minimax_time'] for d in depths]
    alpha_beta_time = [aggregated[d]['alpha_beta_time'] for d in depths]
    
    fig, ax = plt.subplots(figsize=(10, 6))
    
    # Plot lines
    ax.plot(depths, minimax_time, 'o-', linewidth=2.5, markersize=8, 
            label='Minimax (no pruning)', color='#FF6B6B', alpha=0.8)
    ax.plot(depths, alpha_beta_time, 's-', linewidth=2.5, markersize=8, 
            label='Alpha-Beta Pruning', color='#4ECDC4', alpha=0.8)
    
    # Fill area between
    ax.fill_between(depths, minimax_time, alpha_beta_time, alpha=0.1, color='gray')
    
    # Labels and formatting
    ax.set_xlabel('Search Depth', fontsize=12, fontweight='bold')
    ax.set_ylabel('Time Taken (milliseconds)', fontsize=12, fontweight='bold')
    ax.set_title('Connect Four AI: Execution Time vs Search Depth', 
                 fontsize=14, fontweight='bold', pad=20)
    ax.set_xticks(depths)
    ax.set_yscale('log')
    ax.grid(True, alpha=0.3, linestyle='--')
    ax.legend(fontsize=11, loc='upper left', framealpha=0.9)
    
    # Add value labels on points
    for i, depth in enumerate(depths):
        ax.text(depth, minimax_time[i], f'{minimax_time[i]:.0f}ms', 
               ha='right', va='bottom', fontsize=9, fontweight='bold')
        ax.text(depth, alpha_beta_time[i], f'{alpha_beta_time[i]:.0f}ms', 
               ha='left', va='bottom', fontsize=9, fontweight='bold')
    
    plt.tight_layout()
    plt.savefig('time_taken.png', dpi=300, bbox_inches='tight')
    print("✓ Saved plot: time_taken.png")
    plt.close()


def plot_speedup(aggregated):
    """Create plot: speedup factor vs depth"""
    
    depths = sorted(aggregated.keys())
    speedup = []
    
    for depth in depths:
        mm_time = aggregated[depth]['minimax_time']
        ab_time = aggregated[depth]['alpha_beta_time']
        if ab_time > 0:
            speedup.append(mm_time / ab_time)
        else:
            speedup.append(1)
    
    fig, ax = plt.subplots(figsize=(10, 6))
    
    # Plot bars
    colors = ['#95E1D3' if s > 1 else '#F38181' for s in speedup]
    bars = ax.bar(depths, speedup, color=colors, alpha=0.8, edgecolor='black', linewidth=1.5)
    
    # Horizontal line at 1x (no speedup)
    ax.axhline(y=1, color='black', linestyle='--', linewidth=2, alpha=0.5, label='No speedup')
    
    # Labels and formatting
    ax.set_xlabel('Search Depth', fontsize=12, fontweight='bold')
    ax.set_ylabel('Speedup Factor (Minimax Time / Alpha-Beta Time)', fontsize=12, fontweight='bold')
    ax.set_title('Connect Four AI: Alpha-Beta Speedup vs Search Depth', 
                 fontsize=14, fontweight='bold', pad=20)
    ax.set_xticks(depths)
    ax.set_ylim(0, max(speedup) * 1.15)
    ax.grid(True, alpha=0.3, axis='y', linestyle='--')
    ax.legend(fontsize=11)
    
    # Add value labels on bars
    for i, (depth, s) in enumerate(zip(depths, speedup)):
        ax.text(depth, s + 0.05, f'{s:.2f}x', ha='center', va='bottom', 
               fontsize=10, fontweight='bold')
    
    plt.tight_layout()
    plt.savefig('speedup_factor.png', dpi=300, bbox_inches='tight')
    print("✓ Saved plot: speedup_factor.png")
    plt.close()


def main():
    """Main visualization pipeline"""
    print("\n" + "=" * 70)
    print("CONNECT FOUR AI - VISUALIZATION (Phase 7)")
    print("=" * 70 + "\n")
    
    # Read results
    results = read_results_csv()
    if results is None:
        return
    
    # Aggregate by depth
    print("Aggregating results by depth...")
    aggregated = aggregate_by_depth(results)
    print(f"✓ Aggregated data for {len(aggregated)} depths\n")
    
    # Create visualizations
    print("Generating visualizations...\n")
    plot_nodes_expanded(aggregated)
    plot_time_taken(aggregated)
    plot_speedup(aggregated)
    
    print("\n" + "=" * 70)
    print("VISUALIZATION COMPLETE")
    print("=" * 70)
    print("\nGenerated files:")
    print("  • nodes_expanded.png - Nodes vs Depth comparison")
    print("  • time_taken.png - Time vs Depth comparison")
    print("  • speedup_factor.png - Speedup factor vs Depth")
    print("\n")


if __name__ == "__main__":
    main()
